# Architecture

- Next.js is the browser-facing Backend for Frontend.
- FastAPI owns API validation, business orchestration, database access, and AI workflows.
- Feature modules keep HTTP routes, schemas, models, repositories, and services colocated.
- AI workflows live under `backend/src/courtroom_ai/ai`.
