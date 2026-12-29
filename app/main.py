"""CODEX CLOUD X entry point."""
import asyncio
import sys
from app.core.logging import setup_logging, logger
from app.database.connection import init_db
from app.telegram.bot import run_bot
from app.core.config import settings


def main():
    setup_logging()
    logger.info("codex_starting", model=settings.model_name, workspace=str(settings.workspace_dir))
    init_db()
    logger.info("database_initialized")

    if not settings.bot_token:
        logger.error("missing_bot_token", msg="Set BOT_TOKEN in .env")
        print("ERROR: BOT_TOKEN not set. Copy .env.example to .env and configure.")
        sys.exit(1)

    try:
        asyncio.run(run_bot())
    except KeyboardInterrupt:
        logger.info("shutdown_requested")
    except Exception as e:
        logger.error("fatal_error", error=str(e))
        sys.exit(1)


if __name__ == "__main__":
    main()
