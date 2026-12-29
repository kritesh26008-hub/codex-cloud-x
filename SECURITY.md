# SECURITY.md

## Authentication
Only TELEGRAM_OWNER_ID can execute commands or tasks.

## Isolation
- All file operations sandboxed to WORKSPACE_DIR
- Path traversal blocked
- Terminal commands restricted to allowlist

## Secrets
- .env never committed
- No hardcoded tokens
- Audit logs for actions

## Inference
- Only communicates with configured local Ollama endpoint
- Network isolation verified by design (no external AI client code)

## Destructive actions
Require explicit confirmation in future iterations; current build limits via allowlist.

## Recommendations
- Run as non-root user
- Use firewall to block external access to Ollama
- Regular backups via backup.sh
