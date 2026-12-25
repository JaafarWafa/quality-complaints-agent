"""The shape of a complaint once it has been read."""
from typing import Literal

from pydantic import BaseModel, field_validator


class Complaint(BaseModel):
    part: str | None = None
    lot: str | None = None
    defect: str | None = None
    severity: Literal["critical", "minor", "unknown"] = "unknown"
    language: str | None = None

    @field_validator("part", "lot", "defect", "language", mode="before")
    @classmethod
    def null_text_is_none(cls, value):
        # Small models sometimes write the word "null" instead of a real null.
        if isinstance(value, str) and value.strip().lower() in {"", "null", "none"}:
            return None
        return value
