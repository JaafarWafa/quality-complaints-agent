"""Count how often the model gives the expected answer on invented complaints.

Usage: python evaluate.py data/test_complaints.json
"""
import json
import sys

from app.extract import extract
from app.rules import choose_route

FIELDS = ("part", "lot", "defect", "severity", "route", "language")


def is_right(field: str, expected: str | None, found: str | None) -> bool:
    # The model can copy a few more words than the label, such as "light scratches" for "scratch".
    if field in ("part", "defect") and expected and found:
        return expected.lower() in found.lower()
    return expected == found


def main(path: str) -> None:
    with open(path, encoding="utf-8") as file:
        cases = json.load(file)
    right = dict.fromkeys(FIELDS, 0)
    for case in cases:
        complaint = extract(case["text"])
        found = complaint.model_dump() | {"route": choose_route(complaint)}
        for field in FIELDS:
            if is_right(field, case[field], found[field]):
                right[field] += 1
            else:
                print(f"{field}: expected {case[field]}, got {found[field]} | {case['text']}")
    for field in FIELDS:
        print(f"{field}: {right[field]}/{len(cases)}")


if __name__ == "__main__":
    main(sys.argv[1])
