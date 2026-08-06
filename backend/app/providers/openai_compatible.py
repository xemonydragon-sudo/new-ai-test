import os
from collections.abc import AsyncIterator
import httpx
from app.providers.base import AIProvider

class OpenAICompatibleProvider(AIProvider):
    name = "openai-compatible"

    def __init__(self, base_url: str | None = None, api_key: str | None = None) -> None:
        self.base_url = (base_url or os.getenv("OPENAI_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")

    async def stream_chat(self, messages: list[dict], model: str, tools: list[dict] | None = None) -> AsyncIterator[str]:
        if not self.api_key:
            yield "Configure an API key in Settings to enable live model responses."
            return
        payload = {"model": model, "messages": messages, "stream": True}
        if tools:
            payload["tools"] = tools
        headers = {"Authorization": f"Bearer {self.api_key}"}
        async with httpx.AsyncClient(timeout=60) as client:
            async with client.stream("POST", f"{self.base_url}/chat/completions", json=payload, headers=headers) as response:
                response.raise_for_status()
                async for line in response.aiter_lines():
                    if line.startswith("data: ") and line != "data: [DONE]":
                        yield line[6:]
