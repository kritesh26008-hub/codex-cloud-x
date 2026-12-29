# FEATURE-STATUS.md

## Core (Implemented)
- Configuration and settings (including UNCENSORED_MODE)
- SQLite database + models
- Ollama local inference client (temperature/top_p support)
- Filesystem tools with isolation
- Restricted terminal tools
- Tool registry
- Agent orchestrator with 100% uncensored system prompt when enabled
- Telegram bot (owner auth, commands, natural language tasks)
- Project manager
- Memory manager (basic)
- Installer and operational scripts
- Unit and security tests
- Documentation

## Partial
- Git tools (structure ready, basic clone/status via terminal)
- Browser automation (Playwright listed, not auto-launched)
- MCP layer (registration stub, requires approval)
- Skills system (SKILL.md format + one example)
- Quantum simulation (educational classical demo)
- Dashboard (frontend stub, disabled by default)

## Deferred / Limited by environment
- Full multi-agent role prompts (single model sequential)
- Advanced RAG / embeddings (resource constrained)
- Complete systemd service generation
- Full end-to-end acceptance tests requiring live Ollama + Telegram token in this build environment

## Verified in this environment
- File structure
- Path traversal protection
- Command allowlist
- Database initialization
- Configuration loading
