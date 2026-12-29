# ARCHITECTURE.md

## Overview
CODEX CLOUD X is a local-first autonomous coding agent.

Primary interface: Telegram Bot
Inference: Ollama (qwen2.5-coder:1.5b default)
Storage: SQLite + filesystem workspace
Execution: Restricted tools inside workspace

## Layers
1. Telegram Bot (app/telegram/) - owner auth, commands, natural language
2. Orchestrator (app/agents/) - plan → tool → observe loop
3. Tools (app/tools/) - filesystem, terminal (allowlist), git, browser (optional)
4. LLM (app/llm/) - Ollama client only
5. Persistence (app/database/) - projects, sessions, tasks, audit
6. Memory (app/memory/) - compact summaries, project memory

## Security
- Owner allowlist
- Path traversal protection
- Command allowlist
- No external AI calls
- Workspace isolation

## Resource constraints
Single active inference worker.
Conservative context.
Browser and heavy optional features disabled by default.
