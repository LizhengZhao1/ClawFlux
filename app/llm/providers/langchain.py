from typing import Any

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from app.llm.base import LLMClient


class LangChainLLMClient(LLMClient):
    def __init__(
        self,
        model: str,
        api_key: str,
        base_url: str | None = None,
        timeout_seconds: int = 30,
        temperature: float = 0.2,
    ) -> None:
        self._client = ChatOpenAI(
            model=model,
            api_key=api_key,
            base_url=base_url,
            timeout=timeout_seconds,
            temperature=temperature,
        )

    def generate_text(self, prompt: str) -> str:
        messages = [HumanMessage(content=prompt)]
        response = self._client.invoke(messages)
        return str(response.content)

    def structured_generate(self, prompt: str, schema: dict[str, Any]) -> dict[str, Any]:
        structured_llm = self._client.with_structured_output(schema)
        messages = [HumanMessage(content=prompt)]
        result = structured_llm.invoke(messages)
        if isinstance(result, dict):
            return result
        if hasattr(result, "model_dump"):
            return result.model_dump()
        return {}

    def chat(self, messages: list[dict[str, str]]) -> str:
        lc_messages = []
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if role == "system":
                lc_messages.append(SystemMessage(content=content))
            elif role == "user":
                lc_messages.append(HumanMessage(content=content))
            else:
                lc_messages.append(HumanMessage(content=content))

        response = self._client.invoke(lc_messages)
        return str(response.content)
