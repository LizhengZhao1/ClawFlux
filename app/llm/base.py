from typing import Protocol


class LLMClient(Protocol):
    def generate_text(self, prompt: str) -> str:
        ...

    def structured_generate(self, prompt: str, schema: dict) -> dict:
        ...

    def chat(self, messages: list[dict]) -> str:
        ...
