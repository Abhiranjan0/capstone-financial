from .sqlite import SessionLocal
from .models import Memory
import json
from typing import Optional, Dict, Any

def save_session_memory_sqlite(session_id: str, key: str, value: str):
    """Save session memory to SQLite"""
    db = SessionLocal()
    # Check if exists, update or insert
    existing = db.query(Memory).filter_by(session_id=session_id, key=key).first()
    if existing:
        existing.value = value
    else:
        entry = Memory(session_id=session_id, key=key, value=value)
        db.add(entry)
    db.commit()
    db.close()

def get_session_memory_sqlite(session_id: str, key: str) -> Optional[str]:
    """Retrieve session memory from SQLite"""
    db = SessionLocal()
    entry = db.query(Memory).filter_by(session_id=session_id, key=key).first()
    db.close()
    return entry.value if entry else None

def delete_session_sqlite(session_id: str):
    """Delete entire session from SQLite"""
    db = SessionLocal()
    db.query(Memory).filter_by(session_id=session_id).delete()
    db.commit()
    db.close()

def delete_key_sqlite(session_id: str, key: str):
    """Delete specific key from session"""
    db = SessionLocal()
    db.query(Memory).filter_by(session_id=session_id, key=key).delete()
    db.commit()
    db.close()