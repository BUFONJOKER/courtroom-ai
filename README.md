# Courtroom AI

Production-style FastAPI and Next.js monorepo.

## Backend

```powershell
cd backend
uv sync
uv run uvicorn courtroom_ai.main:app --reload --host 0.0.0.0 --port 8000
```

Health endpoint: `http://localhost:8000/api/v1/health`

## Frontend

```powershell
cd frontend
corepack enable
corepack prepare pnpm@latest --activate
pnpm install
pnpm dev
```

The frontend runs at `http://localhost:3000`.
