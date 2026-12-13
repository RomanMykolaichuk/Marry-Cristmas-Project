from html.parser import HTMLParser
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
class Deck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.times=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="section" and "slide" in a.get("class","").split():
            self.times.append(int(a["data-minutes"]))
def test_deck_and_notes():
    d=Deck()
    d.feed((ROOT/"web/day1-presentation.html").read_text(encoding="utf-8"))
    assert d.times==[2,3,3,3,3,4,4,3,3,2]
    assert sum(d.times)==30
    notes=(ROOT/"docs/instructor/rehearsal/day1-speaker-notes.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^## Slide \d+",notes,re.M))==10
    for label in ("**Ask:**","**Listen for:**","**Transition:**"):
        assert notes.count(label)==10
    assert "08–10" in notes and "36–38" in notes
