# Quality Complaints Agent

A small Python API that reads a quality complaint written in free text and returns structured JSON, plus the next step to take.

**Work in progress.** The LLM step is not written yet, so `POST /complaints` returns an error for now. All complaints in this project are invented.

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

## Status

- [ ] LLM extraction
- [ ] Accuracy measured on invented complaints
- [ ] Power Automate flow
- [ ] Copilot Studio agent
