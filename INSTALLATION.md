# INSTALLATION.md

## Prerequisites
- Debian 13 or compatible Linux
- Python 3.11+
- ~4 GB RAM recommended
- Ollama installed (https://ollama.com) with qwen2.5-coder:1.5b
- Telegram Bot Token (from @BotFather)
- Your Telegram user ID (from @userinfobot)

## One-command install
```bash
git clone <repository-url>
cd codex-cloud-x
bash install.sh
```

The installer:
1. Detects OS and resources
2. Installs system packages
3. Creates virtualenv
4. Installs Python dependencies
5. Initializes SQLite database
6. Checks/pulls Ollama model if resources allow
7. Creates .env from template

## Manual configuration
Edit `.env`:
```
BOT_TOKEN=123456:ABC...
TELEGRAM_OWNER_ID=your_numeric_id
```

## Start
```bash
bash start.sh
```

## Verify
```bash
bash diagnose.sh
```

## Optional systemd
Create `/etc/systemd/system/codex-cloud-x.service` (example in docs/) and enable.

## Notes
- No AI API keys required.
- All inference stays local.
- Workspace isolation enforced.
- Dashboard optional (ENABLE_DASHBOARD=false by default).
