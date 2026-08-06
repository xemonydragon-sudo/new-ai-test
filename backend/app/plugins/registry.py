from dataclasses import dataclass, field
from typing import Protocol

class AssistantPlugin(Protocol):
    name: str
    def tools(self) -> list[dict]: ...

@dataclass
class PluginManager:
    plugins: dict[str, AssistantPlugin] = field(default_factory=dict)

    def register(self, plugin: AssistantPlugin) -> None:
        self.plugins[plugin.name] = plugin

    def tool_specs(self) -> list[dict]:
        return [tool for plugin in self.plugins.values() for tool in plugin.tools()]

plugin_manager = PluginManager()
