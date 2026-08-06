from fastapi import APIRouter, Depends, HTTPException, WebSocket
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.core.config import get_settings
from app.db.session import get_db
from app.models.entities import Chat, Message
from app.schemas.chat import ChatRequest, ChatResponse, MemoryIn, MemoryOut
from app.services.memory import MemoryService
from app.services.provider_registry import registry

router = APIRouter(prefix="/api/v1")
memory_service = MemoryService()
DEMO_USER_ID = 1

@router.get("/health")
def health() -> dict:
    return {"status": "ok", "providers": registry.list()}

@router.get("/providers")
def providers() -> list[str]:
    return registry.list()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)) -> ChatResponse:
    settings = get_settings()
    provider_name = request.provider or settings.default_provider
    model = request.model or settings.default_model
    chat_row = Chat(user_id=DEMO_USER_ID, title=request.message[:80], provider=provider_name, model=model)
    db.add(chat_row)
    db.flush()
    db.add(Message(chat_id=chat_row.id, role="user", content=request.message))
    chunks: list[str] = []
    async for chunk in registry.get(provider_name).stream_chat([{"role": "user", "content": request.message}], model):
        chunks.append(chunk)
    content = "".join(chunks)
    db.add(Message(chat_id=chat_row.id, role="assistant", content=content))
    db.commit()
    return ChatResponse(chat_id=chat_row.id, content=content, provider=provider_name, model=model)

@router.post("/chat/stream")
async def stream_chat(request: ChatRequest):
    settings = get_settings()
    provider_name = request.provider or settings.default_provider
    model = request.model or settings.default_model
    async def event_stream():
        async for chunk in registry.get(provider_name).stream_chat([{"role": "user", "content": request.message}], model):
            yield f"data: {chunk}\n\n"
    return StreamingResponse(event_stream(), media_type="text/event-stream")

@router.websocket("/chat/ws")
async def chat_ws(ws: WebSocket):
    await ws.accept()
    while True:
        data = await ws.receive_json()
        provider = data.get("provider", get_settings().default_provider)
        model = data.get("model", get_settings().default_model)
        async for chunk in registry.get(provider).stream_chat([{"role": "user", "content": data["message"]}], model):
            await ws.send_text(chunk)

@router.get("/memories", response_model=list[MemoryOut])
def search_memories(q: str = "", db: Session = Depends(get_db)):
    return memory_service.search(db, DEMO_USER_ID, q)

@router.post("/memories", response_model=MemoryOut)
def create_memory(memory: MemoryIn, db: Session = Depends(get_db)):
    return memory_service.create(db, DEMO_USER_ID, memory.content, memory.kind, memory.pinned)

@router.delete("/memories/{memory_id}")
def delete_memory(memory_id: int, db: Session = Depends(get_db)):
    from app.models.entities import Memory
    memory = db.get(Memory, memory_id)
    if not memory:
        raise HTTPException(404, "Memory not found")
    db.delete(memory)
    db.commit()
    return {"deleted": True}
