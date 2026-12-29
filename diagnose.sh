#!/usr/bin/env bash
set -euo pipefail
echo "=== CODEX CLOUD X Diagnose ==="
source .venv/bin/activate 2>/dev/null || echo "No venv"

echo "Python: $(python --version 2>&1)"
echo "Ollama: $(command -v ollama || echo 'not found')"
if curl -s http://127.0.0.1:11434/api/tags >/dev/null; then
  echo "Ollama API: OK"
  curl -s http://127.0.0.1:11434/api/tags | python -m json.tool | head -20
else
  echo "Ollama API: DOWN"
fi

if [ -f .env ]; then
  echo ".env: present"
  grep -E "BOT_TOKEN|TELEGRAM_OWNER" .env | sed 's/=.*/=*** /'
else
  echo ".env: missing"
fi

python -c "
from app.database.connection import init_db, SessionLocal
from app.database.models import User, Project, Session
init_db()
db = SessionLocal()
print(f'DB OK - Users: {db.query(User).count()}, Projects: {db.query(Project).count()}')
db.close()
" 2>&1 || echo "DB check failed"

echo "=== End diagnose ==="
