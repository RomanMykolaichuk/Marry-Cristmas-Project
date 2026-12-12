"""Verify static portal structure and local resources, without a browser."""
from html.parser import HTMLParser
from pathlib import Path
import re
import csv
from xml.etree import ElementTree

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
    icon = WEB / "favicon.svg"
    assert ElementTree.parse(icon).getroot().tag == "{http://www.w3.org/2000/svg}svg"
    assert icon.read_bytes() == (WEB.parent / "app/static/favicon.svg").read_bytes()
    for file in WEB.glob("*.html"):
        assert 'rel="icon" type="image/svg+xml" href="favicon.svg"' in file.read_text(encoding="utf-8"), file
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
            file, _, fragment = ref.partition("#")
            assert (WEB / file).is_file(), ref
            if fragment:
                target = Portal()
                target.feed((WEB / file).read_text(encoding="utf-8"))
                assert fragment in target.ids, ref
    for label in ("WHY", "WHAT", "HOW", "EXPECTED RESULT", "VERIFY", "APPLY", "RECOVERY"):
        assert html.count(f"<dt>{label}</dt>") == 6
    assert "S11A" in html and "not yet available" in html
    lab = (WEB / "playground.html").read_text(encoding="utf-8")
    page = Portal()
    page.feed(lab)
    assert len(set(page.ids)) == len(page.ids)
    assert all(x in page.ids for x in ("challenge", "experiment", "tool-lab", "verify"))
    assert "Offline learning simulation" in lab
    for ref in page.refs:
        if ref.startswith("#"):
            assert ref[1:] in page.ids, ref
        else:
            file, _, fragment = ref.partition("#")
            assert not re.match(r"^(https?:|/)", file), ref
            assert (WEB / file).is_file(), ref
            if fragment:
                target = Portal()
                target.feed((WEB / file).read_text(encoding="utf-8"))
                assert fragment in target.ids, ref
    guide = Portal()
    guide.feed((WEB / "demo-guide.html").read_text(encoding="utf-8"))
    for ref in guide.refs:
        file, _, fragment = ref.partition("#")
        assert (WEB / file).is_file(), ref
        if fragment:
            target = Portal()
            target.feed((WEB / file).read_text(encoding="utf-8"))
            assert fragment in target.ids, ref
    for name, required in [
        ("missions.html", [*(f"mission{i}" for i in range(6)), "concepts", "assessment", "advanced"]),
        ("cases.html", ["research", "literature", "planner"]),
    ]:
        material = Portal()
        material.feed((WEB / name).read_text(encoding="utf-8"))
        assert len(set(material.ids)) == len(material.ids)
        assert all(x in material.ids for x in required), name
        for ref in material.refs:
            file, _, fragment = ref.partition("#")
            if not file:
                assert fragment in material.ids, ref
            else:
                assert not re.match(r"^(https?:|/)", file), ref
                assert (WEB / file).is_file(), ref
                if fragment:
                    target = Portal()
                    target.feed((WEB / file).read_text(encoding="utf-8"))
                    assert fragment in target.ids, ref
    assert (WEB / "data/research.csv").read_text(encoding="utf-8") == (WEB.parent / "reference/data/research_data.csv").read_text(encoding="utf-8")
    def read_case(name):
        with (WEB / "data" / name).open(encoding="utf-8", newline="") as file:
            return list(csv.DictReader(file))
    lit = read_case("literature.csv")
    assert len(lit) == 6
    assert [r["id"] for r in lit if r["topic"] == "education" and int(r["year"]) >= 2025] == ["L2", "L5"]
    assert sorted(r["method"] for r in lit if r["topic"] == "research") == ["case study", "review", "survey"]
    tasks = read_case("planner.csv")
    assert len(tasks) == 6
    total = sum(int(r["hours"]) for r in tasks)
    done = sum(int(r["hours"]) for r in tasks if r["status"] == "done")
    assert (total, done, total - done, round(100 * done / total, 1)) == (33, 13, 20, 39.4)
    assert "DAY 4–5" in (WEB / "worksheet.txt").read_text(encoding="utf-8")
    assert "40 min independent" in (WEB / "missions.html").read_text(encoding="utf-8")
    print("PASS: six missions, playground, demo guide, three academic cases, worksheet and local links.")


if __name__ == "__main__":
    main()
