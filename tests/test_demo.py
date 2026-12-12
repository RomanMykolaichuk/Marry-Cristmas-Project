import asyncio
from fastapi.testclient import TestClient
from app import main
from scripts import capture_demo


def test_demo_page():
    with TestClient(main.app, base_url="http://127.0.0.1:8000") as client:
        page = client.get("/demo")
        assert page.status_code == 200
        assert 'rel="icon" type="image/svg+xml" href="/static/favicon.svg"' in page.text
        assert 'id="question"' in page.text
        assert "Academic question — sent to both modes" in page.text
        assert "Check Groq access" in page.text
        assert "Ask without tools" in page.text
        assert "Ask with tools" in page.text
        assert "Request group C" in page.text
        assert "No evidence." in page.text
        assert 'id="evidence-rows"' in page.text
        assert "Download observed evidence (JSON)" in page.text
        assert client.get("/static/demo.js").status_code == 200
        assert client.get("/static/demo.css").status_code == 200


def test_recorded_evidence_comes_from_real_direct_calls():
    report = asyncio.run(capture_demo.capture())
    assert report["status"] == "PASS"
    assert report["model_execution"] == "NOT CHECKED"
    assert len(report["observations"]) == 4
    assert report["observations"][1]["structured_result"]["difference"] == 14.2
    assert report["observations"][2]["is_error"]
    assert report["observations"][3]["structured_result"]["count"] == 5


def test_capture_failure_does_not_fabricate_results(monkeypatch):
    def fail():
        raise OSError("private information")
    monkeypatch.setattr(capture_demo, "create_client", fail)
    report = asyncio.run(capture_demo.capture())
    assert report["status"] == "FAIL"
    assert "private information" not in str(report)
    assert len(report["observations"]) == 1
    assert report["model_execution"] == "NOT CHECKED"
