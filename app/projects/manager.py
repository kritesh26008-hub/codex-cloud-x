"""Project manager."""
from pathlib import Path
from datetime import datetime
from app.database.connection import SessionLocal
from app.database.models import Project
from app.core.config import settings


class ProjectManager:
    def create(self, name: str, description: str = "") -> Project:
        db = SessionLocal()
        try:
            ws = settings.workspace_dir / name.replace(" ", "_").lower()
            ws.mkdir(parents=True, exist_ok=True)
            proj = Project(
                name=name,
                description=description,
                workspace_path=str(ws),
                created_at=datetime.utcnow(),
            )
            db.add(proj)
            db.commit()
            db.refresh(proj)
            return proj
        finally:
            db.close()

    def list_all(self) -> list[Project]:
        db = SessionLocal()
        try:
            return db.query(Project).all()
        finally:
            db.close()

    def get(self, project_id: int) -> Project | None:
        db = SessionLocal()
        try:
            return db.query(Project).filter(Project.id == project_id).first()
        finally:
            db.close()
