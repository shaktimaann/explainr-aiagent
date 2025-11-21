# Explainr — Multi‑Level Concept Explanation Agent

This project demonstrates a multi-agent explanation pipeline (CrewAI-style) with a Streamlit frontend and free LLM usage via Groq (Mixtral / LLaMA family).

Features
- Three agents (Simplifier, Intermediate, Technical) run sequentially.
- Streamlit UI shows three explanation levels.
- Uses Groq API (free models like `mixtral-8x7b`) via simple HTTP client.

Requirements
- Python 3.10+
- `GROQ_API_KEY` environment variable set to your Groq API key.

Quick start (Windows PowerShell)

1. Clone or open this folder.
2. Create and activate a virtual environment:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Set your Groq API key (PowerShell):

```powershell
$env:GROQ_API_KEY = "YOUR_KEY_HERE"
```

Optionally set a model (default `mixtral-8x7b`):

```powershell
$env:GROQ_MODEL = "mixtral-8x7b"
```

5. Run the app:

```powershell
streamlit run app.py
```

Notes on Free LLMs
- This project demonstrates Groq HTTP API usage. Groq offers free models like `mixtral-8x7b` and LLaMA variants depending on availability. Consult Groq docs for current model IDs.
- No paid models are used; ensure your Groq account/plan supports the chosen model.

Files
- `app.py` — Streamlit frontend
- `crew/agents.py` — Agent implementations and prompts
- `crew/tasks.py` — Task and TaskResult dataclasses
- `crew/crew.py` — Orchestrator running agents sequentially
- `utils/llm_client.py` — Minimal Groq HTTP client
- `requirements.txt` — Python dependencies
- `README.md` — This file

Extending to other free providers
- To add Gemini Flash or other free tiers, implement another client in `utils/` and swap `get_client()` to use it when configured.

License
- MIT-style: use freely.
