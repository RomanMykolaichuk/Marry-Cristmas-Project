"""Check an actual MCP hub using 1–8 independent SDK clients."""
import argparse
import asyncio
from getpass import getpass
import json
import os
from time import perf_counter

import httpx
from hub.client import LOCAL_URL, check_client, validate_url
from hub.server import validate_token


async def probe(url, token, clients):
    # Verify anonymous access is denied, without sending any secret.
    async with httpx.AsyncClient(timeout=15, trust_env=False, follow_redirects=False) as http:
        response = await http.post(url, json={"jsonrpc":"2.0","id":1,"method":"tools/list"},
                                   headers={"Accept":"application/json, text/event-stream"})
        if response.status_code != 401:
            raise RuntimeError("Anonymous request did not return 401 at the application boundary.")
    async def one(index):
        start = perf_counter()
        try:
            async with asyncio.timeout(45):
                result = await check_client(url, token)
            return {"client":index, "status":"PASS", "elapsed_ms":round((perf_counter()-start)*1000), **result}
        except Exception as error:
            return {"client":index, "status":"FAIL", "error_type":type(error).__name__}
    results = await asyncio.gather(*(one(i+1) for i in range(clients)))
    return {"transport":"streamable-http","anonymous_request":"401",
            "clients":clients,"passed":sum(r["status"]=="PASS" for r in results),"results":results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=LOCAL_URL)
    parser.add_argument("--clients", type=int, choices=range(1,9), default=1)
    args = parser.parse_args()
    try:
        validate_url(args.url)
        token = validate_token(os.environ.get("MCP_HUB_TOKEN") or getpass("Temporary workshop token: "))
        report = asyncio.run(probe(args.url, token, args.clients))
        print(json.dumps(report, indent=2))
        return 0 if report["passed"] == args.clients else 1
    except Exception as error:
        print("FAIL:", type(error).__name__, "— check endpoint, token, tunnel and server status.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
