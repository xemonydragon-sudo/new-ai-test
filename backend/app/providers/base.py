from abc import ABC, abstractmethod
from collections.abc import AsyncIterator

class AIProvider(ABC):
    name: str

    @abstractmethod
    async def stream_chat(self, messages: list[dict], model: str, tools: list[dict] | None = None) -> AsyncIterator[str]:
        """Stream chat completion chunks."""
        raise NotImplementedError
