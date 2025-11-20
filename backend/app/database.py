"""Database models and initialization."""
import os
from pathlib import Path
from datetime import datetime
from sqlalchemy import create_engine, Column, String, Integer, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from app.config import settings


Base = declarative_base()


class EventStore(Base):
    """Event store table model."""
    
    __tablename__ = "event_store"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(String, nullable=False)
    error = Column(String, nullable=True)
    hostname = Column(String, nullable=True)
    message = Column(String, nullable=True)
    sessionid = Column(String, nullable=True)
    status = Column(String, nullable=True)
    turn_response = Column(String, nullable=True)  # JSON string of turn response
    created_at = Column(DateTime, default=datetime.now, nullable=False)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)


def get_engine():
    """Create and return database engine."""
    db_path = Path(settings.database_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    
    database_url = f"sqlite:///{db_path}"
    return create_engine(database_url, connect_args={"check_same_thread": False})


def init_db():
    """Initialize database tables."""
    engine = get_engine()
    Base.metadata.create_all(bind=engine)
    return engine


def get_session_maker():
    """Create and return session maker."""
    engine = init_db()
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)


SessionLocal = get_session_maker()


def get_db():
    """Dependency for database sessions."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

