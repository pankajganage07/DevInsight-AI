# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

DevInsight AI is a phased AI code assistant (mini Copilot + code explainer) built with FastAPI + LangChain. The current codebase is **Phase 1** — a REST API scaffold with SQLite persistence. AI explanation generation is stubbed; LangChain integration is the next major milestone.

**Planned stack:** FastAPI backend, React frontend (empty), LangChain for LLM chains/agents, FAISS for vector search (Phase 2+), OpenAI/HuggingFace for LLMs.

## Development Commands

All commands run from the `backend/` directory:

```bash
# Install dependencies
cd backend && poetry install

# Run dev server
cd backend && uvicorn app.main:app --reload

# API docs available at
http://localhost:8000/docs
```

No test runner, linter, or formatter is configured yet.

## Architecture

The backend follows a strict 4-layer pattern:

```
endpoints → services → repositories → SQLAlchemy ORM (SQLite)
```

- **`app/api/endpoints/`** — FastAPI route handlers; inject services via `Depends`
- **`app/services/`** — Business logic layer; thin pass-throughs now, AI logic will go here
- **`app/repositories/`** — All DB queries using `session.query()` (synchronous, legacy-style ORM)
- **`app/models/`** — SQLAlchemy ORM models (`File`, `Explanation`); registered with `Base`
- **`app/schemas/`** — Pydantic v2 request/response models
- **`app/api/dependencies.py`** — Wires `get_db → Repository → Service` via FastAPI `Depends`
- **`app/db/base.py`** — SQLite engine + `SessionLocal`; DB file is `./devinsight.db` relative to the `backend/` working directory
- **`app/main.py`** — App entry point; calls `Base.metadata.create_all(engine)` on startup; imports models with `# noqa: F401` to register them before `create_all`

## Domain Model

Two core entities with a one-to-many relationship:

- **`File`** — stores uploaded code snippets (`name`, `content`, `language`)
- **`Explanation`** — AI-generated explanation for a file (`explanation`, `file_id` FK)

Key routes:
- `POST /api/v1/files/` — upload a code file
- `POST /api/v1/files/{file_id}/explanations` — generate an explanation (currently a stub; AI logic replaces this in Phase 1 completion)

## Known Issues

- **Import inconsistency in `app/api/routers.py`:** the explanation router is imported with a `backend.app.` prefix while the file router uses `app.`. This will cause an `ImportError`; all imports must use the `app.` prefix (relative to `backend/`).
- **Synchronous DB sessions:** `get_db` is a plain generator, not `async def`. FastAPI endpoints are `async` but use sync sessions — acceptable for SQLite now, but will need `asyncpg`/`aiosqlite` for production.
- **Hardcoded SQLite path:** `sqlite:///./devinsight.db` in `app/db/base.py` — no environment variable abstraction yet.
