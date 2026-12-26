# Courtroom AI Backend

FastAPI backend managed with uv.

```powershell
uv sync
uv run uvicorn courtroom_ai.main:app --reload --host 0.0.0.0 --port 8000
```

Health endpoint: `GET /api/v1/health`