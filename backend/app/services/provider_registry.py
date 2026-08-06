import os
from app.providers.base import AIProvider
from app.providers.openai_compatible import OpenAICompatibleProvider

class ProviderRegistry:
    def __init__(self) -> None:
        self._providers: dict[str, AIProvider] = {
            "openai-compatible": OpenAICompatibleProvider(),
            "openai": OpenAICompatibleProvider(),
            "openrouter": OpenAICompatibleProvider("https://openrouter.ai/api/v1", os.getenv("OPENROUTER_API_KEY")),
            "ollama": OpenAICompatibleProvider(os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"), "ollama"),
            "lm-studio": OpenAICompatibleProvider(os.getenv("LM_STUDIO_BASE_URL", "http://localhost:1234/v1"), "lm-studio"),
            "anthropic": OpenAICompatibleProvider(os.getenv("ANTHROPIC_OPENAI_BASE_URL", "https://api.anthropic.com/v1"), os.getenv("ANTHROPIC_API_KEY")),
            "gemini": OpenAICompatibleProvider(os.getenv("GEMINI_OPENAI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai"), os.getenv("GOOGLE_API_KEY")),
            "grok": OpenAICompatibleProvider(os.getenv("GROK_OPENAI_BASE_URL", "https://api.x.ai/v1"), os.getenv("GROK_API_KEY")),
            "deepseek": OpenAICompatibleProvider(os.getenv("DEEPSEEK_OPENAI_BASE_URL", "https://api.deepseek.com/v1"), os.getenv("DEEPSEEK_API_KEY")),
        }

    def get(self, name: str) -> AIProvider:
        return self._providers[name]

    def list(self) -> list[str]:
        return sorted(self._providers)

registry = ProviderRegistry()
