"""Check the published pack, source equality, checksum and offline references."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from scripts.package_portal import build, FILES, WEB
from scripts.check_portal import Portal

ONLINE = {"downloads/mcp-learning-offline.zip", "downloads/mcp-learning-offline.zip.sha256"}


def main():
    with TemporaryDirectory() as directory:
        first = build(Path(directory) / "site-a")
        second = build(Path(directory) / "site-b")
        assert first.read_bytes() == second.read_bytes(), "Archive must be reproducible"
        digest = hashlib.sha256(first.read_bytes()).hexdigest()
        assert first.with_suffix(".zip.sha256").read_text(encoding="ascii").split()[0] == digest
        with ZipFile(first) as archive:
            assert archive.testzip() is None
            assert set(archive.namelist()) == set(FILES) | {"START-HERE.txt"}
            assert len(archive.namelist()) == len(FILES) + 1
            pages = {}
            for name in FILES:
                assert archive.read(name) == (WEB / name).read_bytes()
                if name.endswith(".html"):
                    page = Portal()
                    page.feed(archive.read(name).decode("utf-8"))
                    assert len(page.ids) == len(set(page.ids))
                    pages[name] = page
            for name, page in pages.items():
                for ref in page.refs:
                    path, _, fragment = ref.partition("#")
                    if path in ONLINE:
                        assert name == "help.html" and (first.parent.parent / path).is_file()
                        continue
                    target = path or name
                    assert target in FILES, (name, ref)
                    if fragment:
                        assert fragment in pages[target].ids, (name, ref)
        assert set(p.relative_to(first.parent.parent).as_posix() for p in first.parent.parent.rglob("*") if p.is_file()) == set(FILES) | ONLINE
    print("PASS: reproducible public-only archive, SHA-256, source assets and offline links.")


if __name__ == "__main__":
    main()
