"""Explicit live Groq SDK check. Never prints the key, raw error body or answer."""
import asyncio
from app import providers


async def main():
    try:
        model, _, headers = providers.configuration("groq")
        print("Configured model:", model)
        catalogue = await providers.check_groq()
        print("Catalogue:", catalogue["note"])
        messages = [{"role": "user", "content": "Reply with one word: OK."}]
        passed = True
        for label, request in [
            ("Official minimal SDK request", lambda: asyncio.to_thread(
                providers.groq_request, headers, {"model": model, "messages": messages})),
            ("Application SDK adapter", lambda: providers.complete("groq", messages, [])),
        ]:
            try:
                result = await request()
                msg = result[1] if isinstance(result, tuple) else result["choices"][0]["message"]
                content = msg.get("content")
                ok = isinstance(content, str) and bool(content.strip())
                passed &= ok
                print(label + ":", "PASS" if ok else "FAIL — empty content")
            except providers.ProviderError as exc:
                passed = False
                print(label + ": FAIL —", str(exc))
            except (KeyError, IndexError, TypeError, AttributeError):
                passed = False
                print(label + ": FAIL — unexpected response format")
        return 0 if passed else 1
    except providers.ProviderError as exc:
        print("Configuration:", str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
