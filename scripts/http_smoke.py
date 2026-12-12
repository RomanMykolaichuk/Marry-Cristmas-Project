"""Start the actual local HTTP host and verify its routes; no external providers."""
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]


def main():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    opener = build_opener(ProxyHandler({}))
    def get(path):
        with opener.open(base + path, timeout=40) as response:
            return json.load(response)
    def call(name, arguments):
        request = Request(base + "/api/tools/call", data=json.dumps({"name": name, "arguments": arguments}).encode(),
                          headers={"Content-Type": "application/json"}, method="POST")
        with opener.open(request, timeout=40) as response:
            return json.load(response)
    env = {k: v for k, v in os.environ.items() if k not in ("GROQ_API_KEY", "GROQ_MODEL", "OLLAMA_MODEL", "OLLAMA_BASE_URL")}
    env.update({"GROQ_API_KEY": "", "GROQ_MODEL": "", "OLLAMA_MODEL": ""})
    process = subprocess.Popen([sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1",
                                "--port", str(port)], cwd=ROOT, env=env)
    try:
        for _ in range(100):
            if process.poll() is not None:
                raise RuntimeError("Local web process stopped before readiness.")
            try:
                assert get("/api/health")["status"] == "web_host_ready"
                break
            except (URLError, OSError):
                time.sleep(.2)
        else:
            raise RuntimeError("Local web process did not become ready.")
        assert get("/api/dataset")["count"] == 10
        assert len(get("/api/tools")["tools"]) == 3
        assert call("compare_groups", {"group_a": "A", "group_b": "B"})["result"]["difference"] == 14.2
        try:
            call("get_group_data", {"group": "C"})
        except HTTPError as exc:
            assert exc.code == 422
        else:
            raise AssertionError("Invalid group accepted.")
        assert call("get_group_data", {"group": "A"})["result"]["count"] == 5
        assert get("/api/diagnostics")["core_status"] == "PASS"
        print("PASS: actual loopback HTTP host, dataset, discovery, tool call, rejection, recovery and diagnostics.")
    finally:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)


if __name__ == "__main__":
    main()
