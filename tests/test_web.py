"""Exercise HTTP routes against the real MCP subprocess, not a mock calculator."""
from fastapi.testclient import TestClient

from app import main


def browser():
    return TestClient(main.app, base_url="http://127.0.0.1:8000")


def test_page_and_assets():
    with browser() as client:
        page = client.get("/")
        assert page.status_code == 200
        assert "Academic Research Toolbox" in page.text
        assert 'rel="icon" type="image/svg+xml" href="/static/favicon.svg"' in page.text
        icon = client.get("/static/favicon.svg")
        assert icon.status_code == 200
        assert icon.headers["content-type"].startswith("image/svg+xml")
        assert client.get("/favicon.ico").content == icon.content
        assert "View synthetic dataset" in page.text
        assert 'src="/static/merry-christmas-project.avif"' in page.text
        logo = client.get("/static/merry-christmas-project.avif")
        assert logo.status_code == 200
        assert logo.headers["content-type"].startswith("image/avif")
        assert logo.content[4:12] == b"ftypavif"
        assert 'id="dataset-panel"' in page.text
        assert "script-src 'self'" in page.headers["content-security-policy"]
        assert client.get("/static/app.js").status_code == 200
        assert client.get("/static/style.css").status_code == 200
        assert client.get("/api/health").json()["model_required"] is False


def test_discovery_and_real_calls():
    with browser() as client:
        discovery = client.get("/api/tools")
        assert discovery.status_code == 200, discovery.text
        tools = discovery.json()["tools"]
        assert {tool["name"] for tool in tools} == {"get_group_data", "calculate_learning_gain", "compare_groups"}
        assert all(tool["input_schema"] and tool["output_schema"] for tool in tools)
        for name, args, field, expected in [
            ("get_group_data", {"group": "A"}, "count", 5),
            ("calculate_learning_gain", {"group": "A"}, "mean_gain", 22.0),
            ("calculate_learning_gain", {"group": "B"}, "mean_gain", 7.8),
            ("compare_groups", {"group_a": "A", "group_b": "B"}, "difference", 14.2),
        ]:
            response = client.post("/api/tools/call", json={"name": name, "arguments": args})
            assert response.status_code == 200, response.text
            data = response.json()
            assert data["result"][field] == expected
            assert data["trace"]["mode"] == "real_mcp"
            assert "tools/call: " + name in data["trace"]["events"]


def test_rejected_calls_and_recovery():
    with browser() as client:
        invalid = client.post("/api/tools/call", json={"name": "get_group_data", "arguments": {"group": "C"}})
        assert invalid.status_code == 422
        assert "Choose A or B" in invalid.json()["error"]
        assert invalid.json()["trace"]["status"] == "tool_error"
        missing = client.post("/api/tools/call", json={"name": "get_group_data", "arguments": {}})
        assert missing.status_code == 422
        unknown = client.post("/api/tools/call", json={"name": "read_file", "arguments": {"path": "private"}})
        assert unknown.status_code == 404
        valid = client.post("/api/tools/call", json={"name": "calculate_learning_gain", "arguments": {"group": "B"}})
        assert valid.status_code == 200
        assert valid.json()["result"]["mean_gain"] == 7.8


def test_local_boundary():
    with browser() as client:
        assert client.get("/", headers={"Host": "external.example"}).status_code == 400
        assert client.post("/api/tools/call", json={}, headers={"Origin": "https://external.example"}).status_code == 403
        assert client.post("/api/tools/call", content="plain").status_code == 415
        assert client.post("/api/tools/call", json={"name": "x", "arguments": {"x": "z" * 9000}}).status_code == 413


def test_connection_error(monkeypatch):
    def unavailable():
        raise OSError("private diagnostic")
    monkeypatch.setattr(main, "create_client", unavailable)
    with browser() as client:
        response = client.get("/api/tools")
        assert response.status_code == 503
        assert response.json()["trace"]["status"] == "connection_error"
        assert "private diagnostic" not in response.text


def test_dataset_preview_matches_real_mcp_records():
    with browser() as client:
        preview = client.get("/api/dataset")
        assert preview.status_code == 200, preview.text
        payload = preview.json()
        assert payload["mode"] == "direct_dataset_preview"
        assert payload["source"] == "reference/data/research_data.csv"
        assert payload["count"] == 10
        assert len(payload["records"]) == 10
        assert "trace" not in payload
        for group, expected in [("A", 22.0), ("B", 7.8)]:
            rows = [row for row in payload["records"] if row["group"] == group]
            result = client.post("/api/tools/call", json={"name": "get_group_data", "arguments": {"group": group}})
            assert result.status_code == 200, result.text
            assert rows == result.json()["result"]["records"]
            assert len(rows) == 5
            assert sum(row["post_test"] - row["pre_test"] for row in rows) / len(rows) == expected


def test_dataset_preview_error_is_safe(monkeypatch):
    def unavailable():
        raise main.research.ResearchError("private file path")
    monkeypatch.setattr(main.research, "load_records", unavailable)
    with browser() as client:
        response = client.get("/api/dataset")
        assert response.status_code == 503
        assert response.json()["ok"] is False
        assert "private file path" not in response.text
        assert "records" not in response.json()
