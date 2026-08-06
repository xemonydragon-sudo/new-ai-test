from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=20000)
    chat_id: int | None = None
    provider: str | None = None
    model: str | None = None
    stream: bool = True

class ChatResponse(BaseModel):
    chat_id: int
    content: str
    provider: str
    model: str

class MemoryIn(BaseModel):
    content: str = Field(min_length=1, max_length=10000)
    kind: str = "fact"
    pinned: bool = False

class MemoryOut(MemoryIn):
    id: int
