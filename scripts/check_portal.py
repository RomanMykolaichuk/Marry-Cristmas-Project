"""Verify static portal structure and local resources, without a browser."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import csv
import json
from zipfile import ZipFile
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


def check_day4(slug, expected, minimum):
    page = (WEB / f"day4-{slug}.html").read_text(encoding="utf-8")
    spec = json.loads(page.split('id="activity">', 1)[1].split("</script>", 1)[0])
    assert spec["lang"] == "en" and spec["minutes"] == 20 and spec["pass"] == 75
    assert sum(chapter["minutes"] for chapter in spec["chapters"]) == 20
    assert sum(item["credit"] for item in spec["blocks"]) == expected
    assert (expected * spec["pass"] + 99) // 100 == minimum
    if slug == "test":
        project = json.loads((WEB.parent / "docs/instructor/rehearsal/day4-test.json").read_text(encoding="utf-8"))
        assert [lesson["code"] for lesson in project["lessons"]] == ["Q2"] * 3
        assert spec["blocks"] == [dict(item, credit=True) for lesson in project["lessons"] for item in lesson["blocks"]]
        assert sum(item["type"] == "numeric" for item in spec["blocks"]) == 3
        assert len(set(item["body"] for item in spec["blocks"])) == expected
        paper = page.split("<noscript>", 1)[1].split("</noscript>", 1)[0]
        for item in spec["blocks"]:
            assert escape(item["body"]) in paper
            options = item.get("options", "").splitlines()
            for option in options:
                assert f"<li>{escape(option)}</li>" in paper
            key = chr(64 + int(item["key"])) if options else item["key"] + " " + item["unit"]
            assert f'<b>{key}</b> · {escape(item["feedback"])}' in paper
    else:
        assert len(spec["chapters"]) == 6
    with ZipFile(WEB / f"day4-{slug}-scorm12.zip") as scorm:
        assert scorm.testzip() is None
        manifest = ElementTree.fromstring(scorm.read("imsmanifest.xml"))
        assert manifest.findtext(".//{*}schemaversion") == "1.2"
        resource, = manifest.findall(".//{*}resource")
        assert resource.get("href") == "index.html"
        assert resource.get("{http://www.adlnet.org/xsd/adlcp_rootv1p2}scormtype") == "sco"
        player = scorm.read("index.html").decode("utf-8")
        exported, _ = json.JSONDecoder().raw_decode(player.split("const spec=", 1)[1])
        assert exported == spec, f"Browser and LMS differ for {slug}"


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
    live = Portal()
    live.feed((WEB / "day3-live.html").read_text(encoding="utf-8"))
    assert len(live.ids) == len(set(live.ids))
    assert {"opening", "plain", "compare", "wrapper", "agent", "tasks", "quiz", "reveal", "project", "kit"} <= set(live.ids)
    assert set(live.refs) == {"favicon.svg", "index.html#day3", "starter-lab.html#research", "missions.html#mission4"}
    assert "day3-live.html" in parser.refs
    assert {"day4-mcp.html", "day4-test.html"} <= set(parser.refs)
    assert "day5-closing.html" in parser.refs
    for name in ("missions.html", "day5-presentation.html"):
        day5 = Portal()
        day5.feed((WEB / name).read_text(encoding="utf-8"))
        assert "day5-closing.html" in day5.refs, name
    closing = Portal()
    closing.feed((WEB / "day5-closing.html").read_text(encoding="utf-8"))
    assert {"opening", "question", "answer", "note", "greeting"} <= set(closing.ids)
    assert "index.html#day5" in closing.refs
    check_day4("mcp", 2, 2)
    check_day4("test", 12, 9)
    assert 'href="day3-live.html"' in (WEB / "missions.html").read_text(encoding="utf-8")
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
        ("day4-mcp.html", ["run", "activity", "continue"]),
        ("day4-test.html", ["run", "activity", "continue"]),
    ]:
        material = Portal()
        material.feed((WEB / name).read_text(encoding="utf-8"))
        assert len(set(material.ids)) == len(material.ids)
        assert all(x in material.ids for x in required), name
        if name == "missions.html":
            assert {"day4-mcp.html", "day4-test.html", "day4-mcp-scorm12.zip", "day4-test-scorm12.zip"} <= set(material.refs)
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
    print("PASS: six missions, playground, demo guide, three academic cases, worksheet, Day 4 SCORM parity and local links.")


if __name__ == "__main__":
    main()
