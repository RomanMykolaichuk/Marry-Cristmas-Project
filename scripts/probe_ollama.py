"""Explicit local SDK probe; no model download, secrets or automatic remote calls."""
import asyncio
from app import providers


async def main():
    try:
        model, url, _ = providers.configuration("ollama")
        print("Configured model:", model)
        client = providers.ollama_client(url.removesuffix("/api/chat"), providers.ollama_timeout())
        try:
            listing = await asyncio.to_thread(client.list)
            names = [m.model for m in listing.models]
            print("Local catalogue:", "model listed" if model in names else "configured name not listed; check ollama list")
        except Exception:
            print("Local catalogue: FAIL — check running Ollama service")
            return 1
        finally:
            client.close()
        _, message = await providers.complete("ollama", [{"role":"user","content":"Reply with one word: OK."}], [])
        ok = bool((message.get("content") or "").strip())
        print("Official SDK completion:", "PASS" if ok else "FAIL — empty final content")
        return 0 if ok else 1
    except providers.ProviderError as exc:
        print("FAIL —", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
