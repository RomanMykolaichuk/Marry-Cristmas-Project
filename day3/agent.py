"""Ask a model to use the independently running Research CP4 server."""

import argparse
import asyncio
import json
import logging
import os

from app import model_chat, providers
from day3 import TOKEN_FILE, URL
from hub.client import connect

QUESTION = ("Compare the mean learning gains for groups A and B. "
            "Give both gains and A minus B in score points.")
PROMPTS = {
    "1": "Show the synthetic records for group A and their count.",
    "2": "What is the mean learning gain for group B in score points?",
    "3": QUESTION,
    "4": "Compare the mean learning gains in reverse order. Give B minus A in score points.",
}
RECOVERY = "Choose D3 1 Server in Run Task or run python -m day3.server. Check port 8766 and the two-hour session."


def client():
    """Read at connection time so restarting terminal 1 also refreshes the token."""
    return connect(URL, TOKEN_FILE.read_text(encoding="ascii"))


def show(event, value):
    print(f"  [{event}] {json.dumps(value, ensure_ascii=False)}", flush=True)


async def direct():
    """An explicit model-free comparison. Never substitute this for a missing model call."""
    print("DIRECT MCP | no model")
    try:
        async with asyncio.timeout(20), client() as cp4:
            catalogue = [tool.name for tool in (await cp4.list_tools()).tools]
            show("tools/list", catalogue)
            if set(catalogue) != model_chat.ALLOWED:
                print("Unexpected catalogue. Check the CP4 server.")
                return False
            args = {"group_a": "A", "group_b": "B"}
            show("tools/call", {"name": "compare_groups", "arguments": args})
            reply = await cp4.call_tool("compare_groups", args)
            if reply.is_error or not reply.structured_content:
                print("CP4 comparison failed. Check the CSV in terminal 1.")
                return False
            show("result", reply.structured_content)
            return True
    except (OSError, ValueError, ExceptionGroup, TimeoutError):
        print(RECOVERY)
        return False


async def ask(provider, prompt, with_tools=True):
    print(f"\n{'WITH CP4' if with_tools else 'WITHOUT TOOLS'} | {prompt}", flush=True)
    report = await model_chat.run_chat(
        provider, prompt, with_tools, client_factory=client,
        transport="streamable-http", observe=show,
    )
    if report["error"]:
        print("Incomplete:", report["error"])
        if report["evidence_status"] == "connection_error":
            print(RECOVERY)
        return False
    print("Answer:", report["answer"])
    if not with_tools:
        print("Baseline only. No MCP access.")
        return True
    if report["evidence_status"] != "tool_backed":
        print("NO SUCCESSFUL MCP CALL. This answer has no tool evidence.")
        return False
    print("MCP returned data. Check the tool, arguments, sign and units against the answer.")
    return True


async def run(args):
    if args.provider == "direct":
        return await direct()
    if args.provider == "ollama":
        settings = providers.settings()
        if "OLLAMA_MODEL" not in settings:
            os.environ["OLLAMA_MODEL"] = "llama3.2:3b"
        if "OLLAMA_THINK" not in settings:
            os.environ["OLLAMA_THINK"] = "default"
    model, _, _ = providers.configuration(args.provider)
    print(f"Research Data Analyst | {args.provider} | {model}")
    if args.provider == "groq":
        print("Cloud mode. Only use synthetic prompts and synthetic CP4 records.")
    if args.ask:
        return await ask(args.provider, args.ask, not args.no_tools)
    print("Each question starts fresh. Enter a question or choose a shortcut.")
    print("  0  Compare without tools       Enter / 3  Compare A minus B with CP4")
    print("  1  Records for A               2  Mean gain for B      4  B minus A")
    print("  d  Direct MCP check            q  Quit")
    while True:
        try:
            choice = input("\nResearch > ").strip()
        except EOFError:
            return True
        if choice == "q":
            return True
        if choice == "d":
            await direct()
        elif choice == "0":
            await ask(args.provider, QUESTION, with_tools=False)
        else:
            await ask(args.provider, PROMPTS.get(choice, choice or QUESTION))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=("ollama", "groq", "direct"))
    parser.add_argument("--ask", help="Ask once and exit. Otherwise open the interactive menu.")
    parser.add_argument("--no-tools", action="store_true", help="Run --ask without MCP.")
    parser.add_argument("--send-synthetic", action="store_true",
                        help="Allow sending reviewed synthetic data and prompts to Groq.")
    args = parser.parse_args()
    if args.provider == "groq" and not args.send_synthetic:
        parser.error("Groq is a cloud service. Review the data and add --send-synthetic.")
    if args.provider == "direct" and (args.ask or args.no_tools):
        parser.error("Direct mode runs a fixed MCP check without a model.")
    if args.no_tools and not args.ask:
        parser.error("Use --no-tools with --ask or press 0 in the menu.")
    logging.getLogger().setLevel(logging.WARNING)
    try:
        return 0 if asyncio.run(run(args)) else 1
    except providers.ProviderError as error:
        print(error)
        return 1
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
