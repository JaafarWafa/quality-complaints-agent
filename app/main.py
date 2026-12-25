from fastapi import FastAPI
from pydantic import BaseModel, Field

from app import extract as extractor
from app.rules import choose_route, missing_fields
from app.schema import Complaint

app = FastAPI(title="Quality Complaints Agent")


class Message(BaseModel):
    text: str = Field(min_length=1, max_length=5000)


class Result(BaseModel):
    complaint: Complaint
    missing: list[str]
    route: str


@app.post("/complaints", response_model=Result)
def read_complaint(message: Message) -> Result:
    complaint = extractor.extract(message.text)
    return Result(
        complaint=complaint,
        missing=missing_fields(complaint),
        route=choose_route(complaint),
    )
