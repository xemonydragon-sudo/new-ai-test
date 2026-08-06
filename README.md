# Open Assistant Platform

A production-oriented, modular AI assistant starter for Windows, Linux, and Docker. It includes a FastAPI backend, React/TypeScript frontend, provider abstraction, plugin system, memory/RAG foundations, Discord/Twitch integration stubs, and deployment documentation.

## Quick start

```powershell
cp .env.example .env
docker compose up --build
```

Backend: http://localhost:8000/docs  
Frontend: http://localhost:5173

## Features included

- Multi-provider AI gateway: OpenAI-compatible, Ollama, Anthropic, Gemini, Grok, DeepSeek, OpenRouter, LM Studio, and custom endpoints.
- Streaming chat API over Server-Sent Events and WebSocket endpoint.
- JWT auth, password hashing, per-user settings, encrypted API-key storage hooks, and rate limiting middleware.
- SQLAlchemy models for users, chats, messages, memories, files, plugins, characters, settings, and logs.
- Memory search/edit/delete/pin APIs and RAG document ingestion scaffolding.
- Plugin registry that can load installable Python plugins without core changes.
- React UI with dark mode, responsive sidebar, streaming chat, settings/provider switcher, and memory panel.
- Discord, Twitch, voice, vision, web, image generation, VTuber, and coding assistant module boundaries.
- Tests, Docker, compose, GitHub Actions, and documentation.

## Repository layout

```text
backend/      FastAPI application, services, integrations, tests
frontend/     React + TypeScript + Tailwind app
docs/         Architecture, API, plugin, deployment, troubleshooting docs
plugins/      Example installable plugins
deploy/       Installer scripts and production helpers
.github/      CI/CD workflows
```

See `docs/ARCHITECTURE.md` and `docs/INSTALLATION.md` for details.
