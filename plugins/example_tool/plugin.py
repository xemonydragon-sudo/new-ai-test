class ExampleToolPlugin:
    name = "example-tool"
    def tools(self) -> list[dict]:
        return [{"type": "function", "function": {"name": "get_time", "description": "Return server time", "parameters": {"type": "object", "properties": {}}}}]
