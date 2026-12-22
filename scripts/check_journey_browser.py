"""Exercise the published layout and offline archive with real Chromium.

Requires the test-only Playwright package and Chromium, not participant software.
"""
import hashlib
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from zipfile import ZipFile
from playwright.sync_api import sync_playwright, expect
from scripts.package_portal import build, FILES


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def challenge(page):
    expect(page.locator("#reveal")).to_be_hidden()
    page.locator('input[name="vote"][value="unknown"]').check()
    page.get_by_role("button", name="Reveal evidence").click()
    expect(page.locator("#vote-feedback")).to_contain_text("Correct")
    expect(page.locator("#reveal")).to_be_visible()


def experiments(page):
    page.locator("#pre-a").fill("55")
    page.locator("#prediction").select_option("A")
    page.get_by_role("button", name="Calculate and verify").click()
    expect(page.locator("#experiment-result")).to_contain_text("A: 30 points; B: 20 points; A − B: 10 points")
    page.locator("#pre-a").fill("65")
    page.locator("#prediction").select_option("tie")
    page.get_by_role("button", name="Calculate and verify").click()
    expect(page.locator("#experiment-result")).to_contain_text("Equal observed gains")
    page.locator("#missing").click()
    page.locator("#prediction").select_option("unknown")
    page.get_by_role("button", name="Calculate and verify").click()
    expect(page.locator("#experiment-result")).to_contain_text("missing scores are not zero")
    page.locator("#reset-experiment").click()
    expect(page.locator("#pre-b")).to_have_value("50")


def tool_and_evidence(page):
    page.locator("#tool").select_option("compare_groups")
    page.get_by_role("button", name="Simulate tool call").click()
    expect(page.locator("#tool-feedback")).to_contain_text("Correct tool")
    expect(page.locator("#tool-output")).to_contain_text('"difference": 14.2')
    page.locator("#bad-group").click()
    expect(page.locator("#tool-feedback")).to_contain_text("Rejected")
    page.locator("#group-a").fill("A")
    page.get_by_role("button", name="Simulate tool call").click()
    expect(page.locator("#tool-feedback")).to_contain_text("Correct tool")
    page.locator("#tool").select_option("get_group_data")
    page.get_by_role("button", name="Simulate tool call").click()
    expect(page.locator("#tool-feedback")).to_contain_text("does not directly answer")
    for value, feedback in [("causal","does not establish causality"), ("real","not a real MCP call"), ("observed","Correct")]:
        page.locator(f'input[name="claim"][value="{value}"]').check()
        page.get_by_role("button", name="Check my conclusion").click()
        expect(page.locator("#verify-feedback")).to_contain_text(feedback)



def verify_slide_layout(page, slide, label):
    """Check real rendered boxes and text fragments, not only slide visibility."""
    failures = slide.evaluate("""el => {
        const errors = [];
        const rect = n => n.getBoundingClientRect();
        const frame = rect(el);
        const eps = 2;
        const visible = n => n.getClientRects().length > 0;
        const inside = (r, box) => r.left >= box.left-eps && r.right <= box.right+eps &&
            r.top >= box.top-eps && r.bottom <= box.bottom+eps;
        const name = n => n.tagName + (n.className && typeof n.className === 'string' ? '.'+n.className : '');
        const children = [...el.children].filter(n=>visible(n));
        for(let i=0;i<children.length;i++){
            const r=rect(children[i]);
            if(!inside(r,frame)) errors.push(name(children[i])+' outside slide');
            if(i && rect(children[i-1]).bottom > r.top+eps)
                errors.push(name(children[i-1])+' overlaps '+name(children[i]));
        }
        for(const n of el.querySelectorAll('.main > div, .visual > *, article, .boundary, .stack, .takeaway p, h1, .lead, .kicker')){
            if(visible(n) && !inside(rect(n),frame)) errors.push(name(n)+' outside slide');
        }
        // Text ranges catch overflow from a child even if the parent's box fits.
        const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
        let node;
        while((node=walker.nextNode())){
            if(!node.textContent.trim())continue;
            const parent=node.parentElement;
            if(!parent || parent.closest('svg') || !visible(parent))continue;
            const range=document.createRange();range.selectNodeContents(node);
            const region=parent.closest('article, .boundary, .takeaway, .main, header, footer') || el;
            for(const r of range.getClientRects()){
                if(r.width>0 && r.height>0 && (!inside(r,frame)||!inside(r,rect(region))))
                    errors.push('text overflow: '+node.textContent.trim().slice(0,70));
            }
        }
        return [...new Set(errors)];
    }""")
    assert not failures, (label, failures)


def verify_all_decks(page, url, evidence):
    """Exercise the daily decks and the closing slides at desktop, compact and mobile sizes."""
    decks = [(day, f"day{day}-presentation.html", count)
             for day, count in [(1,10),(2,4),(3,8),(4,5),(5,6)]]
    decks.append(("5-closing", "day5-closing.html", 5))
    for width,height in [(1920,1080),(1366,768),(1280,720),(1024,600),(390,844)]:
        page.set_viewport_size({"width":width,"height":height})
        for day, path, count in decks:
            page.goto(url + path)
            page.evaluate("document.fonts.ready")
            for index in range(count):
                expect(page.locator("#slide-status")).to_have_text(f"{index+1} / {count}")
                slide=page.locator(".slide:visible")
                verify_slide_layout(page,slide,f"day{day} slide{index+1} {width}x{height}")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2"), (day,index,width)
                if (width,height)==(1366,768) or (day==3 and index in (6,7) and width==1024):
                    slide.screenshot(path=str(evidence/f"layout-d{day}-s{index+1}-{width}.png"))
                if index+1<count:
                    page.keyboard.press("ArrowRight")
    # Verify print layout and actual PDF page count at the chosen 16:9 paper size.
    import re
    page.set_viewport_size({"width":1366,"height":768})
    for day, path, count in decks:
        page.goto(url + path)
        page.emulate_media(media="print")
        expect(page.locator(".slide:visible")).to_have_count(count)
        # Browser print media has the screen viewport in DOM; the CSS fixes
        # the page size to 320 x 180 mm, so measure every slide here too.
        for index in range(count):
            verify_slide_layout(page,page.locator(".slide").nth(index),f"print day{day} slide{index+1}")
        pdf=page.pdf(prefer_css_page_size=True,print_background=True)
        assert len(re.findall(rb"/Type\s*/Page\b",pdf))==count, (day,"PDF page count")
        (evidence/f"day{day}-print.pdf").write_bytes(pdf)
        page.emulate_media(media="screen")
    print("PASS: all 38 slides at five viewport sizes; print layout and PDF page counts.")


def christmas_finale(page, base):
    """Check the three launch points, the delayed answer and the return to Day 5."""
    for start in ("index.html#day5", "missions.html#mission5", "day5-presentation.html"):
        page.goto(base + start)
        page.locator('a[href="day5-closing.html"]').click()
        expect(page.locator("#opening")).to_be_visible()
        page.keyboard.press("ArrowRight")
        expect(page.locator("#question")).to_be_visible()
        expect(page.locator("#answer")).to_be_hidden()
        page.get_by_role("button", name="Next slide").click()
        expect(page.locator("tbody")).to_contain_text("+20")
        page.keyboard.press("ArrowRight")
        expect(page.locator("#note")).to_be_visible()
        page.keyboard.press("End")
        expect(page.locator("#greeting")).to_be_visible()
        page.locator('a[href="index.html#day5"]').click()
        expect(page).to_have_url(base + "index.html#day5")


def day4_course(page):
    expect(page.locator("h1")).to_have_text("From a Python function to an MCP tool")
    # Complete the practice interactions, then diagnose the two cases.
    page.evaluate("""() => {
        const next = () => document.querySelector('#next').click()
        const check = () => document.querySelector('#check').click()
        const answer = n => {
            document.querySelector('.box input[value="' + n + '"]').click()
            check()
            next()
        }
        document.querySelector('.box summary').click()
        next()
        document.querySelectorAll('.box select').forEach((box,i) => {
            box.value = spec.blocks[1].rows.split('\\n')[i].split('|').pop().trim()
        })
        check()
        next()
        next()
        for (const n of [2,3,1]) answer(n)
        for (const line of spec.blocks[6].rows.split('\\n')) {
            Array.from(document.querySelectorAll('.box button.option')).find(el => el.textContent === line).click()
        }
        check()
        next()
        for (const [n,why] of [[3,'Missing from the list'],[2,'The field names differ']]) {
            answer(n)
            document.querySelector('.box textarea').value = why
            document.querySelector('.box .check').click()
            next()
        }
    }""")
    expect(page.locator("#result")).to_have_text("Passed · 2 of 2 correct")
    page.locator("#continue").click()


def day4_assessment(page, misses):
    expect(page.locator("h1")).to_have_text("MCP workshop final assessment")
    page.locator("#check").click()
    expect(page.locator("#next")).to_be_disabled()
    # Independent answer sequence. Numbers in strings are typed, other values are option indices.
    for i, value in enumerate([2, "-7", 4, 1, 3, "-14.2", 1, 4, 2, "12", 3, 2]):
        if isinstance(value, str):
            page.locator(".box input").fill("999" if i < misses else value)
        else:
            option = value % 4 + 1 if i < misses else value
            page.locator(f'.box input[value="{option}"]').check()
        page.locator("#check").click()
        expect(page.locator("#msg")).to_contain_text("Review follows at the end")
        page.locator("#next").click()
    expect(page.locator("#run details:not(.outline)")).to_have_count(12)
    result = ("Passed" if misses <= 3 else "Not passed") + f" · {12-misses} of 12 correct"
    expect(page.locator("#result")).to_have_text(result)
    if misses > 3:
        expect(page.locator("#continue")).to_be_hidden()
        page.get_by_role("button", name="Try again").click()
        expect(page.locator("#record")).to_be_hidden()
    else:
        with page.expect_download() as saved:
            page.locator("#save").click()
        assert result in saved.value.path().read_text(encoding="utf-8")
        page.locator("#continue").click()
        expect(page.locator('input[data-day="4"]')).not_to_be_checked()


def main():
    evidence = Path("journey-evidence")
    evidence.mkdir(exist_ok=True)
    with TemporaryDirectory() as temp:
        root = Path(temp)
        site = root / "Marry-Cristmas-Project"
        archive = build(site)
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(root)))
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        url = f"http://127.0.0.1:{server.server_port}/Marry-Cristmas-Project/"
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                context = browser.new_context(viewport={"width":1280,"height":900}, accept_downloads=True)
                errors, external = [], []
                def route(request_route):
                    if request_route.request.url.startswith(url):
                        request_route.continue_()
                    else:
                        external.append(request_route.request.url)
                        request_route.abort()
                context.route("**/*", route)
                page = context.new_page()
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                page.goto(url)
                expect(page.locator("input[data-day]")).to_have_count(6)
                page.locator('input[data-day="0"]').check()
                page.reload()
                expect(page.locator("#progress-label")).to_have_text("1 of 6 missions marked complete")
                page.locator("#reset-progress").click()
                expect(page.locator("#progress-label")).to_have_text("0 of 6 missions marked complete")
                page.get_by_role("link", name="Start the first challenge").click()
                challenge(page)
                experiments(page)
                tool_and_evidence(page)
                page.screenshot(path=str(evidence / "playground.png"), full_page=True)
                page.goto(url)
                page.locator('input[data-day="1"]').check()
                page.get_by_role("link",name="Choose Advanced →").click()
                expect(page.locator("#day2")).to_contain_text("180 MIN TOTAL")
                expect(page.locator("#day4")).to_contain_text("Resume Day 2")
                page.get_by_role("link",name="Vibe Coding Lab",exact=True).click()
                expect(page.locator("#research")).to_contain_text("compare_groups")
                expect(page.locator("#literature")).to_contain_text("L2/L5/L7")
                expect(page.locator("#planner")).to_contain_text("63.6%")
                page.goto(url)
                expect(page.locator('input[data-day="1"]')).to_be_checked()
                page.get_by_role("link",name="Choose Essential →").click()
                expect(page.locator("#mission2")).to_contain_text("40 min independent")
                page.goto(url+"missions.html#mission4")
                expect(page.locator("#mission4")).to_contain_text("40 min independent")
                page.locator("#mission4 summary").click()
                for slug in ("mcp", "test"):
                    name = f"day4-{slug}-scorm12.zip"
                    with page.expect_download() as package:
                        page.locator(f'#mission4 a[href="{name}"]').click()
                    assert package.value.path().read_bytes() == (site/name).read_bytes()
                page.locator('#mission4 a[href="day4-mcp.html"]').click()
                day4_course(page)
                day4_assessment(page, 4)
                day4_assessment(page, 3)
                page.goto(url+"cases.html#literature")
                expect(page.locator("#literature")).to_contain_text("Academic writing support")
                with page.expect_download() as dl:
                    page.locator('#literature a[href="data/literature.csv"]').click()
                assert dl.value.path().read_bytes() == (site/"data/literature.csv").read_bytes()
                page.goto(url+"help.html#offline")
                with page.expect_download() as dl:
                    page.get_by_role("link", name="Download offline learning pack (ZIP)").click()
                downloaded = root/"download.zip"
                dl.value.save_as(downloaded)
                assert downloaded.read_bytes() == archive.read_bytes()
                with page.expect_download() as dl:
                    page.get_by_role("link", name="SHA-256 checksum").click()
                assert dl.value.path().read_text().split()[0] == hashlib.sha256(downloaded.read_bytes()).hexdigest()
                page.goto(url+"starter-lab.html#research")
                with page.expect_download() as dl:
                    page.locator('a[href="downloads/starters/research-cp0-ready.zip"]').click()
                assert dl.value.path().read_bytes() == (site/"downloads/starters/research-cp0-ready.zip").read_bytes()
                for day, count in [(1,10),(2,4),(3,8),(4,5),(5,6)]:
                    page.goto(url+f"day{day}-presentation.html")
                    expect(page.locator(".slide:visible")).to_have_count(1)
                    expect(page.locator("#slide-status")).to_have_text(f"1 / {count}")
                    page.get_by_role("button",name="Next slide").click()
                    expect(page.locator("#slide-status")).to_have_text(f"2 / {count}")
                    page.get_by_role("button",name="Previous slide").click()
                    expect(page.locator("#slide-status")).to_have_text(f"1 / {count}")
                    page.keyboard.press("End")
                    expect(page.locator("#slide-status")).to_have_text(f"{count} / {count}")
                    page.keyboard.press("Home")
                    expect(page.locator("#slide-status")).to_have_text(f"1 / {count}")
                    page.screenshot(path=str(evidence/f"day{day}-deck.png"),full_page=True)
                    page.emulate_media(media="print")
                    expect(page.locator(".slide:visible")).to_have_count(count)
                    page.emulate_media(media="screen")
                christmas_finale(page, url)
                verify_all_decks(page, url, evidence)
                page.set_viewport_size({"width":390,"height":844})
                for name in FILES:
                    if name.endswith(".html"):
                        response = page.goto(url+name)
                        assert response.status == 200, name
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
                page.goto(url)
                page.screenshot(path=str(evidence/"portal-mobile.png"), full_page=True)
                assert not errors, errors
                assert not external, external
                context.close()
                print("PASS: hosted-style subpath, real browser interactions, progress, downloads, all mobile pages; no external requests.")
                offline = root/"offline"
                with ZipFile(downloaded) as z:
                    z.extractall(offline)
                context = browser.new_context(offline=True)
                page = context.new_page()
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                page.goto((offline/"index.html").as_uri())
                page.locator('#day4 a[href="day4-mcp.html"]').click()
                day4_course(page)
                day4_assessment(page, 0)
                christmas_finale(page, offline.as_uri() + "/")
                page.get_by_role("link", name="Start the first challenge").click()
                challenge(page)
                experiments(page)
                tool_and_evidence(page)
                for day, count in [(1,10),(2,4),(3,8),(4,5),(5,6)]:
                    page.goto((offline/f"day{day}-presentation.html").as_uri())
                    expect(page.locator("#slide-status")).to_have_text(f"1 / {count}")
                    page.get_by_role("button",name="Next slide").click()
                    expect(page.locator("#slide-status")).to_have_text(f"2 / {count}")
                page.goto((offline/"advanced.html").as_uri()+"#day2")
                expect(page.locator("#day2")).to_contain_text("180 MIN TOTAL")
                page.goto((offline/"vibe-coding.html").as_uri()+"#day4")
                expect(page.locator("#day4")).to_contain_text("third")
                page.goto((offline/"missions.html").as_uri()+"#assessment")
                expect(page.locator("#assessment")).to_contain_text("Essential")
                assert not errors, errors
                context.close()
                context = browser.new_context(java_script_enabled=False, offline=True)
                page = context.new_page()
                page.goto((offline/"index.html").as_uri())
                page.get_by_role("link", name="manual and printable activities").click()
                expect(page.locator("#day2")).to_contain_text("Missing")
                expect(page.locator("#answers")).to_contain_text("14.2")
                page.screenshot(path=str(evidence/"manual-fallback.png"), full_page=True)
                page.locator('#day4 a[href="day4-test.html"]').click()
                expect(page.locator("noscript section")).to_have_count(12)
                page.locator("noscript summary").click()
                expect(page.locator("noscript details li")).to_have_count(12)
                page.goto((offline/"day5-closing.html").as_uri())
                expect(page.locator(".slide:visible")).to_have_count(5)
                for day, count in [(1,10),(2,4),(3,8),(4,5),(5,6)]:
                    page.goto((offline/f"day{day}-presentation.html").as_uri())
                    expect(page.locator(".slide:visible")).to_have_count(count)
                context.close()
                browser.close()
                print("PASS: extracted file:// archive, network offline, manual fallback with JavaScript disabled.")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


if __name__ == "__main__":
    main()
