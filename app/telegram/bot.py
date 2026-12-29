"""Telegram bot primary interface."""
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    filters, ContextTypes,
)
from app.core.config import settings
from app.core.logging import logger
from app.database.connection import SessionLocal, init_db
from app.database.models import User, Session as ChatSession, Task, Project
from app.agents.orchestrator import Orchestrator
from app.llm.ollama import get_ollama


class CodexBot:
    def __init__(self):
        self.orchestrator = Orchestrator()
        self.ollama = get_ollama()

    def is_owner(self, user_id: int) -> bool:
        return user_id == settings.telegram_owner_id

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        if not self.is_owner(user.id):
            await update.message.reply_text("Unauthorized. Owner only.")
            return
        keyboard = [
            [InlineKeyboardButton("New Chat", callback_data="new_chat"),
             InlineKeyboardButton("Projects", callback_data="projects")],
            [InlineKeyboardButton("Sessions", callback_data="sessions"),
             InlineKeyboardButton("Status", callback_data="status")],
            [InlineKeyboardButton("Models", callback_data="models"),
             InlineKeyboardButton("Help", callback_data="help")],
        ]
        await update.message.reply_text(
            "CODEX CLOUD X\nLocal AI Coding Agent\n\nReady.",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )

    async def help_cmd(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self.is_owner(update.effective_user.id):
            return
        text = """Commands:
/start - Main menu
/status - System status
/new - New session
/projects - List projects
/models - Model status
/health - Health check

Or just describe what you want in natural language.
"""
        await update.message.reply_text(text)

    async def status(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self.is_owner(update.effective_user.id):
            return
        healthy = await self.ollama.health_check()
        models = await self.ollama.list_models()
        text = f"Ollama: {'OK' if healthy else 'DOWN'}\nModels: {len(models)}\nActive model: {settings.model_name}"
        await update.message.reply_text(text)

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self.is_owner(update.effective_user.id):
            await update.message.reply_text("Unauthorized.")
            return

        text = update.message.text or ""
        if not text:
            return

        db = SessionLocal()
        try:
            # Get or create active session
            session = db.query(ChatSession).filter(ChatSession.is_active == True).first()
            if not session:
                session = ChatSession(title="Auto Session")
                db.add(session)
                db.commit()
                db.refresh(session)

            # Create task
            task = Task(
                session_id=session.id,
                objective=text,
                status="QUEUED",
            )
            db.add(task)
            db.commit()
            db.refresh(task)

            await update.message.reply_text(f"Task #{task.id} started...\nProcessing with local model.")

            # Run orchestrator (in background for long tasks, but simple await for now)
            result = await self.orchestrator.run_task(task.id, text)

            await update.message.reply_text(f"Task #{task.id} result:\n\n{result[:3500]}")
        except Exception as e:
            logger.error("message_handler_error", error=str(e))
            await update.message.reply_text(f"Error: {e}")
        finally:
            db.close()

    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        if not self.is_owner(query.from_user.id):
            return
        data = query.data
        if data == "status":
            healthy = await self.ollama.health_check()
            await query.edit_message_text(f"Status: Ollama {'OK' if healthy else 'DOWN'}")
        elif data == "new_chat":
            await query.edit_message_text("New session ready. Send your request.")
        elif data == "help":
            await query.edit_message_text("Describe what you want to build or fix.")
        else:
            await query.edit_message_text(f"Action: {data}")


def build_application() -> Application:
    if not settings.bot_token:
        raise ValueError("BOT_TOKEN not configured")
    app = Application.builder().token(settings.bot_token).build()
    bot = CodexBot()
    app.add_handler(CommandHandler("start", bot.start))
    app.add_handler(CommandHandler("help", bot.help_cmd))
    app.add_handler(CommandHandler("status", bot.status))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, bot.handle_message))
    app.add_handler(CallbackQueryHandler(bot.button_callback))
    return app


async def run_bot():
    init_db()
    application = build_application()
    logger.info("telegram_bot_starting")
    await application.initialize()
    await application.start()
    await application.updater.start_polling()
    logger.info("telegram_bot_running")
    # Keep alive
    while True:
        await asyncio.sleep(3600)
