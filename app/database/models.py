"""SQLAlchemy models for CODEX CLOUD X."""
from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, DateTime, Boolean, ForeignKey, JSON, Index,
)
from sqlalchemy.orm import relationship
from app.database.connection import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True, index=True, nullable=False)
    username = Column(String(255))
    is_owner = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    workspace_path = Column(String(1024), nullable=False)
    language = Column(String(50))
    framework = Column(String(100))
    git_url = Column(String(512))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    memory = Column(JSON, default=dict)

    sessions = relationship("Session", back_populates="project")


class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True)
    title = Column(String(255), default="New Session")
    project_id = Column(Integer, ForeignKey("projects.id"))
    model_name = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    context_summary = Column(Text)
    is_active = Column(Boolean, default=True)

    project = relationship("Project", back_populates="sessions")
    messages = relationship("Message", back_populates="session")


class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    role = Column(String(50))  # user, assistant, system, tool
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    meta = Column(JSON, default=dict)  # renamed from metadata (reserved)

    session = relationship("Session", back_populates="messages")


class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    project_id = Column(Integer, ForeignKey("projects.id"))
    objective = Column(Text)
    status = Column(String(50), default="QUEUED")  # QUEUED, PLANNING, RUNNING, TESTING, COMPLETED, FAILED, CANCELLED, INTERRUPTED
    current_step = Column(String(255))
    planned_steps = Column(JSON, default=list)
    result = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class TaskEvent(Base):
    __tablename__ = "task_events"
    id = Column(Integer, primary_key=True)
    task_id = Column(Integer, ForeignKey("tasks.id"))
    event_type = Column(String(100))
    message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class ModelConfig(Base):
    __tablename__ = "model_configs"
    id = Column(Integer, primary_key=True)
    name = Column(String(255), unique=True)
    source = Column(String(512))
    context_length = Column(Integer, default=4096)
    temperature = Column(Integer, default=0.2)  # stored as int * 100 or float via JSON
    is_active = Column(Boolean, default=False)


class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    action = Column(String(255))
    details = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


# Indexes
Index("ix_messages_session", Message.session_id)
Index("ix_tasks_status", Task.status)
Index("ix_tasks_project", Task.project_id)
