# Backend Implementation Guide

This document maps the backend's current files to the code that is intended to
be added as Courtroom AI is implemented. The modules are currently a mixture
of working starter code and placeholders; the functions below are a plan, not a
claim that every feature already exists.

## Application and shared infrastructure

| File | Planned responsibility and code |
| --- | --- |
| `src/courtroom_ai/__init__.py` | Backend package marker and package-level metadata, if needed. Keep this file free of application startup side effects. |
| `src/courtroom_ai/main.py` | Create the FastAPI application and connect shared resources. Implement `lifespan(app)` to initialize and close the database engine, Redis, and external clients; `create_app()` to configure FastAPI, middleware, exception handlers, and routers; expose `app` for Uvicorn and tests. |
| `src/courtroom_ai/core/__init__.py` | Core infrastructure package marker. |
| `src/courtroom_ai/core/config.py` | Define typed `Settings` for application name, environment, API prefix, database URL, provider keys, and service options; implement cached `get_settings()`. Validate required production settings and keep secrets in environment variables. |
| `src/courtroom_ai/core/logging.py` | Configure structured application logging. Add `configure_logging()` and any request-context/correlation-ID helpers used by middleware. |
| `src/courtroom_ai/core/security.py` | Add password hashing and token/password verification helpers when authentication is implemented, such as `hash_password()`, `verify_password()`, and access-token creation/validation. Never log credentials or tokens. |
| `src/courtroom_ai/core/exceptions.py` | Define domain-specific exceptions (for example not-found, conflict, and provider errors) and map them to consistent API error responses. |
| `src/courtroom_ai/api/__init__.py` | API package marker. |
| `src/courtroom_ai/api/dependencies.py` | Define reusable FastAPI dependencies such as `get_db_session()` and `get_current_user()`. Dependencies should yield/close request-scoped resources and return clear authorization errors. |
| `src/courtroom_ai/api/v1/__init__.py` | Version 1 API package marker. |
| `src/courtroom_ai/api/v1/router.py` | Assemble versioned routers with `include_router()`. Include health and feature routers only when their endpoints are ready. |
| `src/courtroom_ai/api/v1/endpoints/__init__.py` | Endpoint package marker for shared, non-feature-specific endpoints. |
| `src/courtroom_ai/api/v1/endpoints/health.py` | Provide `GET /health` and a `health_check()` handler. Expand to readiness checks only when dependencies need to be probed; avoid exposing secrets or internal diagnostics. |

## Database and migrations

| File | Planned responsibility and code |
| --- | --- |
| `src/courtroom_ai/db/__init__.py` | Database package marker. |
| `src/courtroom_ai/db/base.py` | Define the SQLAlchemy `DeclarativeBase` and import/register model metadata for Alembic. |
| `src/courtroom_ai/db/session.py` | Create the async SQLAlchemy engine and session factory from settings; provide a request-scoped session dependency/context manager and an orderly engine shutdown function. |
| `alembic.ini` | Configure Alembic's migration script location and logging. Keep credentials out of this file. |
| `alembic/` | Store generated, reviewed schema migration revisions. Implement schema changes through migrations rather than ad hoc production database edits. |
| `alembic/README` | Explain how to create, inspect, apply, and roll back migrations for this backend. |

## Feature modules

Each feature keeps its API contract, persistence, and business logic together.
The usual call direction is `router -> service -> repository -> database`;
services may call AI workflows or integrations as appropriate.

### Users — `src/courtroom_ai/features/users/`

| File | Planned responsibility and functions |
| --- | --- |
| `__init__.py` | Feature package marker and selective public exports, if needed. |
| `router.py` | Add user endpoints such as registration, profile retrieval, and profile update. Handlers should validate through schemas and delegate to the service. |
| `schemas.py` | Define request/response models such as `UserCreate`, `UserUpdate`, and `UserRead`; validate inputs and never return password hashes or private fields. |
| `models.py` | Define the SQLAlchemy user model, columns, indexes, and relationships. |
| `repository.py` | Add database operations such as `get_by_id()`, `get_by_email()`, and `create()`. Keep HTTP and business-policy decisions out of this layer. |
| `service.py` | Implement account rules such as `register_user()` and `get_user_profile()`; coordinate password hashing, repository calls, and duplicate-account errors. |

### Chat — `src/courtroom_ai/features/chat/`

| File | Planned responsibility and functions |
| --- | --- |
| `__init__.py` | Feature package marker and selective public exports, if needed. |
| `router.py` | Add conversation/message endpoints. Validate authentication and request size, then delegate to chat services; support streaming responses only when the selected provider path supports safe cancellation and error handling. |
| `schemas.py` | Define request/response models for messages, conversation creation, history pagination, and provider-independent citations/metadata. |
| `models.py` | Define persisted conversation and message models, ownership relationships, timestamps, and indexes. |
| `repository.py` | Implement operations such as `create_conversation()`, `get_conversation()`, `add_message()`, and paginated history retrieval with ownership constraints. |
| `service.py` | Implement `send_message()` and conversation/history orchestration. Enforce access rules, call the agent, persist user and assistant messages, and surface provider failures without returning a fake success. |

### Documents — `src/courtroom_ai/features/documents/`

| File | Planned responsibility and functions |
| --- | --- |
| `__init__.py` | Feature package marker and selective public exports, if needed. |
| `router.py` | Add authenticated upload, status, list, and delete endpoints. Enforce upload size/type limits and return safe document metadata. |
| `schemas.py` | Define upload/status/list response models and validated document metadata. |
| `models.py` | Define document records, processing status, ownership, storage key, and timestamps; do not store raw file bytes in ordinary metadata columns. |
| `repository.py` | Implement metadata persistence and ownership-scoped lookup/list/delete operations. |
| `service.py` | Implement `upload_document()`, `process_document()`, and `delete_document()` orchestration, including storage, extraction, chunking, and indexing. Make processing status and failures explicit. |

### Feature package marker

`src/courtroom_ai/features/__init__.py` will identify the package that contains
the feature modules; it should not import all feature implementations eagerly.

## AI workflows and providers

| File | Planned responsibility and code |
| --- | --- |
| `src/courtroom_ai/ai/__init__.py` | AI package marker. |
| `src/courtroom_ai/ai/llm/__init__.py` | Expose only stable provider abstractions/factories, not concrete provider clients by default. |
| `src/courtroom_ai/ai/llm/factory.py` | Implement `create_chat_model()` based on validated settings and provider selection. Centralize timeouts, retry policy, and model options; never silently switch providers after configuration or provider failure. |
| `src/courtroom_ai/ai/agents/__init__.py` | Agent workflow package marker. |
| `src/courtroom_ai/ai/agents/state.py` | Define typed state passed between graph nodes, including user input, conversation context, retrieved evidence, and response metadata. |
| `src/courtroom_ai/ai/agents/nodes.py` | Implement focused graph node functions such as input validation, evidence retrieval, response generation, and citation checks. Keep side effects and error paths explicit. |
| `src/courtroom_ai/ai/agents/graph.py` | Build and compile the LangGraph workflow; define edges, conditional routing, and bounded execution. Expose a focused invocation/streaming interface for chat services. |
| `src/courtroom_ai/ai/rag/__init__.py` | RAG package marker. |
| `src/courtroom_ai/ai/rag/loader.py` | Implement safe file/document loading and text extraction for explicitly supported formats; reject unsupported or malformed input clearly. |
| `src/courtroom_ai/ai/rag/splitter.py` | Split extracted text into bounded, traceable chunks while preserving source/page metadata. |
| `src/courtroom_ai/ai/rag/embeddings.py` | Implement an embedding-provider adapter and batch embedding function with timeout and provider-error handling. |
| `src/courtroom_ai/ai/rag/retriever.py` | Implement retrieval against the configured index, with user/document access filters, top-k limits, and source metadata for citations. |
| `src/courtroom_ai/ai/tools/__init__.py` | Register narrowly scoped tools callable by agents. Each tool must validate arguments, enforce authorization, and limit side effects. |
| `src/courtroom_ai/ai/prompts/__init__.py` | Keep versioned prompt templates and helper functions for composing system/user context; do not place secrets or untrusted instructions in trusted prompt sections. |
| `src/courtroom_ai/ai/evaluation/__init__.py` | Add offline evaluation datasets, metrics, and runner utilities for answer quality, citation grounding, and regressions. |

## External integrations

| File | Planned responsibility and functions |
| --- | --- |
| `src/courtroom_ai/integrations/__init__.py` | Integration package marker. |
| `src/courtroom_ai/integrations/openai.py` | Wrap the selected OpenAI SDK operations behind application-specific functions such as client creation and health checks. Apply timeouts and translate provider errors explicitly. |
| `src/courtroom_ai/integrations/redis.py` | Create and close a Redis client; add narrowly scoped cache, rate-limit, or queue helpers only when those features are adopted. |
| `src/courtroom_ai/integrations/storage.py` | Define upload/download/delete operations for configured object storage. Validate object keys and keep provider credentials server-side. |

## Tests and project files

| File or directory | Planned responsibility and code |
| --- | --- |
| `tests/conftest.py` | Provide isolated test settings, application/client fixtures, and disposable database/session fixtures. Avoid using production credentials or data. |
| `tests/unit/` | Add fast tests for individual services, validators, AI nodes, and helpers using controlled fakes/mocks at external boundaries. |
| `tests/integration/test_health.py` | Verify the health endpoint's status and response contract. Extend it only for readiness behavior that is part of the public contract. |
| `tests/integration/` | Add API/database integration tests for persistence, authorization, document processing, and chat orchestration with test-only services. |
| `pyproject.toml` | Declare runtime/development dependencies, package metadata, Ruff rules, and pytest settings. Add an AI dependency only when its code is introduced. |
| `uv.lock` | Lock the resolved Python dependency graph. Regenerate with uv when dependency declarations change. |
| `.python-version` | Pin the repository's selected Python development version. |
| `.env.example` | Document non-secret environment variable names and safe local examples. Never put real API keys here. |
| `Dockerfile` | Build and run the backend reproducibly with uv; use non-root runtime settings and production-safe configuration as deployment requirements are finalized. |
| `README.md` | Document backend setup, local run/test/lint commands, configuration, and API entry points. |
