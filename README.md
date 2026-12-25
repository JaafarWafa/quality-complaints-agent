# Quality Complaints Agent

A small Python API that reads a quality complaint written in free text and returns structured JSON, plus the next step to take.

All complaints in this project are invented.

## How it works

1. `POST /complaints` receives the text of a complaint.
2. `app/extract.py` asks an LLM for the part, lot, defect, severity and language.
3. `app/rules.py` chooses the route with plain rules:
   - `urgent`: the complaint is critical, even if details are missing
   - `ask_details`: the part, lot or defect is missing, or the severity is unknown
   - `normal`: everything else

## Run it in GitHub Codespaces

1. Open the repo on GitHub.
2. Click **Code > Codespaces > Create codespace on main**.
3. Wait for the setup to finish. It installs the packages, Ollama and the `llama3.2` model.
4. Run:

```bash
uvicorn app.main:app --reload
```

## Run it on Windows (PowerShell)

Install [Ollama](https://ollama.com) first. It runs the model for free on your computer.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2
uvicorn app.main:app --reload
```

Then open http://localhost:8000/docs

To use another provider that offers an OpenAI-compatible API, set `LLM_BASE_URL`, `LLM_API_KEY` and `LLM_MODEL`.

## Tests

```powershell
python -m pytest
```

The tests replace the LLM with a fixed answer, so they need no model. They check the API and the rules, not the quality of the extraction.

## Results

Measured with `llama3.2` (3B, running locally) on 30 invented complaints in French and English:

| Field | Correct |
| --- | --- |
| Lot number | 30/30 |
| Language | 30/30 |
| Severity | 25/30 |
| Next step (route) | 25/30 |

What to know about these numbers:

- The model missed 1 of the 10 critical complaints (a stopped production line), so a person still has to check the messages.
- The model sometimes invented a lot number (28/30 at first). The code now removes any lot number that is not written in the message. This check was added after seeing those two errors in the same 30 complaints.
- The prompt was adjusted on a separate set of 12 complaints (`data/complaints.json`).

Run it again: `python evaluate.py data/test_complaints.json` (about 7 minutes on 2 CPU cores).

## Status

- [x] LLM extraction
- [x] Accuracy measured on invented complaints
- [ ] Power Automate for desktop flow
- [ ] Copilot Studio agent
