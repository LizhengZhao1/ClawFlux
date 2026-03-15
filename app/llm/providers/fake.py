from app.llm.base import LLMClient


class FakeLLMClient(LLMClient):
    def __init__(self, model: str) -> None:
        self._model = model

    def generate_text(self, prompt: str) -> str:
        return f"[fake:{self._model}] {prompt}"

    def structured_generate(self, prompt: str, schema: dict) -> dict:
        return {"model": self._model, "prompt": prompt, "schema": schema}

    def chat(self, messages: list[dict]) -> str:
        content = " | ".join(message.get("content", "") for message in messages)
        return f"[fake:{self._model}] {content}"
