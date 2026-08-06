# Installation

## Windows

1. Install Docker Desktop and Git.
2. Copy `.env.example` to `.env` and add provider API keys.
3. Run `docker compose up --build` from PowerShell.
4. Open http://localhost:5173 and http://localhost:8000/docs.

## Local backend

```bash
cd backend
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e .[dev]
fastapi dev app/main.py
```
