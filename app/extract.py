"""Turn a complaint message into a Complaint, using an LLM. This is the part to write."""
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


SYSTEM_PROMPT = ""  # TODO 1: tell the model its job, the JSON fields and the severity rule


def extract(message: str) -> Complaint:
    # TODO 2: call get_client().chat.completions.create(...) with MODEL, SYSTEM_PROMPT and message
    # TODO 3: turn the JSON text of the answer into a Complaint and return it
    raise NotImplementedError("Write extract() first")
