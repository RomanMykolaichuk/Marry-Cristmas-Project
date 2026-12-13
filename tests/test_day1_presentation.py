"""Validate all five deck timings and the synchronized notes, not physical rehearsal."""
from html.parser import HTMLParser
from pathlib import Path
import re
import pytest
ROOT=Path(__file__).resolve().parents[1]
class Deck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.times=[]
        self.ids=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="section" and "slide" in a.get("class","").split():
            self.times.append(float(a["data-minutes"]))
            self.ids.append(a["id"])
@pytest.mark.parametrize("day,count,minutes",[(1,10,30),(2,4,5),(3,8,20),(4,5,5),(5,6,15)])
def test_deck_and_notes(day,count,minutes):
    d=Deck()
    html=(ROOT/f"web/day{day}-presentation.html").read_text(encoding="utf-8")
    d.feed(html)
    assert len(d.times)==count and sum(d.times)==minutes
    assert d.ids==[f"slide-{n}" for n in range(1,count+1)]
    assert 'href="day1-presentation.css"' in html
    assert 'src="day1-presentation.js"' in html
    assert f'1 / {count}' in html
    notes=(ROOT/f"docs/instructor/rehearsal/day{day}-speaker-notes.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^## Slide \d+",notes,re.M))==count
    for label in ("**Ask:**","**Listen for:**","**Transition:**"):
        assert notes.count(label)==count
    for name in ("index.html","missions.html"):
        assert f'day{day}-presentation.html' in (ROOT/"web"/name).read_text(encoding="utf-8")
    assert f'day{day}-speaker-notes.md' in (ROOT/"docs/instructor/START-HERE.md").read_text(encoding="utf-8")
    if day==1:
        assert d.times==[2,3,3,3,3,4,4,3,3,2]
        assert "08–10" in notes and "36–38" in notes
    else:
        timings=re.findall(r"\*\*Timing:\*\* ([\d.]+) min · minutes ([\d.]+)–([\d.]+)\.",notes)
        assert [float(x[0]) for x in timings]==d.times
        cursor=0 if day in (2,4) else 10
        for duration,start,end in timings:
            assert float(start)==cursor
            cursor+=float(duration)
            assert float(end)==cursor
        assert cursor==(0 if day in (2,4) else 10)+minutes
