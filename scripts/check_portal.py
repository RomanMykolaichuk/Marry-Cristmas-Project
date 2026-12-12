"""Verify static portal structure and local resources, without a browser."""
from html.parser import HTMLParser
from pathlib import Path
import re

WEB = Path(__file__).resolve().parents[1] / "web"


class Portal(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.refs = []
        self.days = []
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.append(values["id"])
        if "data-day" in values:
            self.days.append(values["data-day"])
        for name in ("href", "src"):
            if name in values:
                self.refs.append(values[name])


def main():
    html = (WEB / "index.html").read_text(encoding="utf-8")
    parser = Portal()
    parser.feed(html)
    assert len(set(parser.ids)) == len(parser.ids)
    assert parser.days == [str(i) for i in range(6)]
    for i in range(6):
        assert f"day{i}" in parser.ids
    for ref in parser.refs:
        if ref.startswith("#"):
            assert ref[1:] in parser.ids, ref
        else:
            assert not re.match(r"^(https?:|/)", ref), ref
            assert (WEB / ref).is_file(), ref
    for label in ("WHY", "WHAT", "HOW", "EXPECTED RESULT", "VERIFY", "APPLY", "RECOVERY"):
        assert html.count(f"<dt>{label}</dt>") == 6
    assert "S11A" in html and "not yet available" in html
    print("PASS: six missions, seven task-card fields, local resources and fragment links.")


if __name__ == "__main__":
    main()
