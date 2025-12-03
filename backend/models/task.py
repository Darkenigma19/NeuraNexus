"""
Simple Task model (placeholder).
You can extend this to SQLAlchemy models if you want persistent tasks.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: str
    prompt: str
    status: str = "created"
    created_at: str = datetime.utcnow().isoformat()
