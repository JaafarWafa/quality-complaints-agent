"""The shape of a complaint once it has been read."""
from typing import Literal

from pydantic import BaseModel


class Complaint(BaseModel):
    part: str | None = None
    lot: str | None = None
    defect: str | None = None
    severity: Literal["critical", "minor", "unknown"] = "unknown"
    language: str | None = None
