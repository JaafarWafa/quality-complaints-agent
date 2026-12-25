"""Plain rules that choose what happens next. No LLM here, so the choice is predictable."""
from app.schema import Complaint

REQUIRED = ("part", "lot", "defect")


def missing_fields(complaint: Complaint) -> list[str]:
    return [name for name in REQUIRED if not getattr(complaint, name)]


def choose_route(complaint: Complaint) -> str:
    # Safety comes first: a critical complaint is urgent even if details are missing.
    if complaint.severity == "critical":
        return "urgent"
    if missing_fields(complaint) or complaint.severity == "unknown":
        return "ask_details"
    return "normal"
