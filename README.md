# TaskPilot

A tiny but realistic full-stack app (FastAPI + React + Postgres) used to demonstrate a modern DevOps stack.

## Run backend locally
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

## API docs
- http://localhost:8000/docs

## Planned structure
- frontend/ – React + Vite (TS)
- backend/  – FastAPI + SQLAlchemy + Alembic
- infra/    – Dockerfiles, docker-compose, IaC

## Conventions
- Branches: feature/*, fix/*, chore/*
- Commits: Conventional Commits (e.g., `feat: add tasks endpoint`)
