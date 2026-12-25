"""These tests replace the LLM with a fixed answer, so they are fast and need no model."""
import pytest
from fastapi.testclient import TestClient

from app import extract as extractor
from app.main import app
from app.schema import Complaint

client = TestClient(app)


@pytest.mark.parametrize(
    "complaint, route, missing",
    [
        (Complaint(part="brake bracket", lot="B-114", defect="crack", severity="critical"), "urgent", []),
        (Complaint(defect="crack", severity="critical"), "urgent", ["part", "lot"]),
        (Complaint(part="cover", lot="C-207", defect="scratch", severity="minor"), "normal", []),
        (Complaint(defect="dimension", severity="minor"), "ask_details", ["part", "lot"]),
        (Complaint(part="cover", lot="C-207", defect="other"), "ask_details", []),
    ],
)
def test_route(monkeypatch, complaint, route, missing):
    monkeypatch.setattr(extractor, "extract", lambda text: complaint)
    body = client.post("/complaints", json={"text": "any message"}).json()
    assert body["route"] == route
    assert body["missing"] == missing


def test_empty_message_is_refused():
    assert client.post("/complaints", json={"text": ""}).status_code == 422


def test_null_written_as_text_counts_as_missing():
    complaint = Complaint(part="null", lot="None", defect="wrong size", severity="minor")
    assert complaint.part is None
    assert complaint.lot is None


@pytest.mark.parametrize(
    "lot, message, expected",
    [
        ("C-207", "Rayures sur le lot C-207.", "C-207"),
        ("L123456", "We are not happy with your last delivery.", None),
        ("inconnu", "Numéro de lot inconnu.", None),
    ],
)
def test_invented_lot_is_removed(lot, message, expected):
    assert extractor.remove_invented(Complaint(lot=lot), message).lot == expected


@pytest.mark.parametrize(
    "part, expected",
    [("Enjoliveurs", "Enjoliveurs"), ("enjoliveur", "enjoliveur"), ("brake pads", None)],
)
def test_invented_part_is_removed(part, expected):
    message = "Rayures légères sur les enjoliveurs du lot N-402."
    assert extractor.remove_invented(Complaint(part=part), message).part == expected
