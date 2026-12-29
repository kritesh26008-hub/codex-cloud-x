#!/usr/bin/env bash
# CODEX CLOUD X Installer
# Target: Debian 13, Linux x86_64, ~4GB RAM, existing Ollama preferred
set -euo pipefail

echo "=== CODEX CLOUD X Installer ==="

# Detect OS
if ! grep -q "Debian" /etc/os-release 2>/dev/null && ! grep -q "Ubuntu" /etc/os-release 2>/dev/null; then
  echo "Warning: Designed for Debian/Ubuntu. Continuing anyway."
fi

# Detect resources
MEM_GB=$(free -g | awk '/^Mem:/{print $2}')
DISK_GB=$(df -BG . | awk 'NR==2{print $4}' | tr -d 'G')
echo "Detected: ${MEM_GB}GB RAM, ${DISK_GB}GB free disk"

if [ "${MEM_GB}" -lt 3 ]; then
  echo "Warning: Low memory. Performance will be limited."
fi

# System packages
echo "Installing system dependencies..."
sudo apt-get update -qq
sudo apt-get install -y -qq python3 python3-venv python3-pip git curl ca-certificates

# Virtual environment
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
source .venv/bin/activate

# Python packages
pip install --upgrade pip -q
pip install -r requirements.txt -q

# Directories
mkdir -p data workspace data/backups

# Database init
python -c "from app.database.connection import init_db; init_db(); print('Database initialized')"

# Ollama check
if command -v ollama >/dev/null 2>&1; then
  echo "Ollama detected."
  if ! curl -s http://127.0.0.1:11434/api/tags >/dev/null; then
    echo "Starting Ollama service..."
    ollama serve >/dev/null 2>&1 &
    sleep 3
  fi
  # Pull default model if missing and resources allow
  if [ "${MEM_GB}" -ge 3 ]; then
    echo "Checking for default model..."
    ollama list | grep -q "qwen2.5-coder:1.5b" || ollama pull qwen2.5-coder:1.5b || echo "Model pull skipped or failed"
  fi
else
  echo "Ollama not found. Install it separately: https://ollama.com"
  echo "Then run: ollama pull qwen2.5-coder:1.5b"
fi

# Config
if [ ! -f .env ]; then
  cp .env.example .env
  echo ""
  echo "Created .env from template."
  echo "Edit .env and set:"
  echo "  BOT_TOKEN=your_telegram_bot_token"
  echo "  TELEGRAM_OWNER_ID=your_telegram_user_id"
  echo ""
  echo "Then run: bash start.sh"
else
  echo ".env already exists. Not overwriting."
fi

echo ""
echo "=== Installation complete ==="
echo "Next: configure .env then bash start.sh"
echo "Health check: bash diagnose.sh"
