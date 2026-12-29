# TROUBLESHOOTING.md

## Ollama not responding
```bash
ollama serve
curl http://127.0.0.1:11434/api/tags
```

## Model missing
```bash
ollama pull qwen2.5-coder:1.5b
```

## Bot not responding
- Check BOT_TOKEN in .env
- Confirm TELEGRAM_OWNER_ID matches your account
- Check logs in data/codex.log

## Low memory
Reduce MAX_CONTEXT_TOKENS and avoid concurrent tasks.
Disable dashboard.

## Database locked
Ensure only one process running. Restart with start.sh.

## Path errors
All work must stay inside workspace/. Do not attempt absolute paths outside it.
