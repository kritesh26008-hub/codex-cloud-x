#!/usr/bin/env bash
set -euo pipefail
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
mkdir -p data/backups
cp data/codex.db data/backups/codex_${TIMESTAMP}.db 2>/dev/null || echo "No DB to backup"
tar -czf data/backups/workspace_${TIMESTAMP}.tar.gz workspace/ 2>/dev/null || true
echo "Backup created in data/backups/"
