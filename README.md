# CODEX CLOUD X
# Advanced Local AI Coding Agent

Autonomous AI software engineering platform running entirely on local hardware with Ollama.

## Primary Interface
Telegram Bot (owner-authenticated)

## AI Runtime
- 100% local inference via Ollama
- Default model: qwen2.5-coder:1.5b
- Uncensored mode: enabled by default (UNCENSORED_MODE=true)
- No external AI APIs required or used

## Target Environment
- Debian 13 / Linux x86_64
- ~4 GB RAM, CPU-only
- Existing Ollama installation preferred

## Quick Start
```bash
git clone <your-repo>
cd codex-cloud-x
bash install.sh
```

See INSTALLATION.md for full details.

## Core Capabilities
- Receive requirements via Telegram
- Inspect and modify existing projects
- Plan, generate, and test code
- Execute controlled terminal commands
- Manage Git repositories
- Persist sessions, tasks, and project memory
- Produce complete project archives

## Security
- Owner allowlist
- Workspace isolation
- Command validation
- No unrestricted root execution
- Secrets never stored in repo

## Status
See FEATURE-STATUS.md and TEST-REPORT.md for current implementation details.
