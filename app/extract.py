"""Turn a complaint message into a Complaint, using an LLM."""
import os

from openai import OpenAI

from app.schema import Complaint

# Default: Ollama on this computer (free). Set the variables to use another provider.
MODEL = os.getenv("LLM_MODEL", "llama3.2")


def get_client() -> OpenAI:
    return OpenAI(
        base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
        api_key=os.getenv("LLM_API_KEY", "ollama"),
    )


SYSTEM_PROMPT = """
You read quality complaints that customers send to a car parts factory.
Extract the facts. Do not answer the customer.

Return only JSON with these fields:
- part: the name of the part, in English and singular. Use null if the message only says "parts" or gives no name.
- lot: the lot number, exactly as written. Use null if there is none. Never invent one.
- defect: the problem in one or two English words, such as crack, scratch or wrong size. Use null if there is none.
- severity: critical, minor or unknown.
- language: the language of the message as a two-letter code, such as en or fr.

How to choose severity:
- critical: a part is cracked or broken, someone could be hurt, or production stopped.
- minor: only the look of the part is affected, such as a light scratch.
- unknown: every other problem, such as a wrong size (too short), missing items, or a complaint with no detail.
If the message is not clearly critical or minor, choose unknown.
"""


def check_lot(complaint: Complaint, message: str) -> Complaint:
    # A real lot number has a digit and is written in the message. Anything else was invented.
    lot = complaint.lot
    if lot and (lot not in message or not any(c.isdigit() for c in lot)):
        complaint.lot = None
    return complaint


def extract(message: str) -> Complaint:
    answer = get_client().chat.completions.parse(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message},
        ],
        response_format=Complaint,
    )
    complaint = answer.choices[0].message.parsed
    if complaint is None:
        raise ValueError("The model did not return a complaint")
    return check_lot(complaint, message)
