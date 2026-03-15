from app.llm.base import LLMClient


class OpenAIStubClient(LLMClient):
    def __init__(self, model: str, api_key: str, base_url: str, timeout_seconds: int) -> None:
        self._model = model
        self._api_key = api_key
        self._base_url = base_url
        self._timeout_seconds = timeout_seconds

    def generate_text(self, prompt: str) -> str:
        return f"[openai_stub:{self._model}] {prompt}"

    def structured_generate(self, prompt: str, schema: dict) -> dict:
        return {"model": self._model, "prompt": prompt, "schema": schema}

    def chat(self, messages: list[dict]) -> str:
        content = " | ".join(message.get("content", "") for message in messages)
        return f"[openai_stub:{self._model}] {content}"
