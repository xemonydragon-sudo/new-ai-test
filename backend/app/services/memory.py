from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.entities import Memory

class MemoryService:
    def search(self, db: Session, user_id: int, query: str) -> list[Memory]:
        stmt = select(Memory).where(Memory.user_id == user_id, Memory.content.ilike(f"%{query}%")).limit(20)
        return list(db.scalars(stmt))

    def create(self, db: Session, user_id: int, content: str, kind: str, pinned: bool) -> Memory:
        memory = Memory(user_id=user_id, content=content, kind=kind, pinned=pinned)
        db.add(memory)
        db.commit()
        db.refresh(memory)
        return memory
