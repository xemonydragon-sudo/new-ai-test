# Architecture

The platform is a modular monorepo. FastAPI exposes REST, streaming, and WebSocket APIs. SQLAlchemy persists users, conversations, memories, files, plugins, characters, settings, and logs in PostgreSQL. Redis is reserved for cache, sessions, streaming fan-out, and background jobs.

Provider adapters implement `AIProvider`, so users can switch OpenAI, Ollama, Anthropic, Gemini, Grok, DeepSeek, OpenRouter, LM Studio, or custom OpenAI-compatible APIs at runtime. Plugins register tool schemas and can later add commands, API routes, and UI pages.

RAG uses the file service to parse uploads, chunk content, embed into pgvector, and inject retrieved snippets into chat context with citations.
