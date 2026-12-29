"""Memory manager - conversation, session, project levels."""
from typing import Optional
from app.database.connection import SessionLocal
from app.database.models import Session as ChatSession, Project


class MemoryManager:
    def summarize_session(self, session_id: int) -> str:
        db = SessionLocal()
        try:
            session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
            if not session:
                return ""
            # Compact summary stored on session
            return session.context_summary or "No summary yet."
        finally:
            db.close()

    def update_project_memory(self, project_id: int, key: str, value: str):
        db = SessionLocal()
        try:
            proj = db.query(Project).filter(Project.id == project_id).first()
            if proj:
                mem = proj.memory or {}
                mem[key] = value
                proj.memory = mem
                db.commit()
        finally:
            db.close()

    def get_relevant(self, project_id: Optional[int], query: str) -> str:
        # Simple retrieval - expand with embeddings later if resources allow
        if not project_id:
            return ""
        db = SessionLocal()
        try:
            proj = db.query(Project).filter(Project.id == project_id).first()
            if proj and proj.memory:
                return str(proj.memory)
            return ""
        finally:
            db.close()
