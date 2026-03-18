from app.core.config import Settings
from app.llm.base import LLMClient
from app.llm.providers.fake import FakeLLMClient
from app.llm.providers.openai_stub import OpenAIStubClient


def _resolve_model(settings: Settings, role: str | None) -> str:
    if role == "planner" and settings.llm_planner_model:
        return settings.llm_planner_model
    if role == "generator" and settings.llm_generator_model:
        return settings.llm_generator_model
    if role == "verifier" and settings.llm_verifier_model:
        return settings.llm_verifier_model
    if role == "summarizer" and settings.llm_summarizer_model:
        return settings.llm_summarizer_model
    return settings.llm_model


def build_llm_client(settings: Settings, role: str | None = None) -> LLMClient:
    provider = settings.llm_provider.lower()
    model = _resolve_model(settings, role)
    if provider == "fake":
        return FakeLLMClient(model)
    if provider == "openai_stub":
        return OpenAIStubClient(
            model=model,
            api_key=settings.llm_api_key,
            base_url=settings.llm_base_url,
            timeout_seconds=settings.llm_timeout_seconds,
        )
    if provider == "openai":
        from app.llm.providers.langchain import LangChainLLMClient
        return LangChainLLMClient(
            model=model,
            api_key=settings.llm_api_key,
            base_url=settings.llm_base_url,
            timeout_seconds=settings.llm_timeout_seconds,
            temperature=settings.llm_temperature,
        )
    return FakeLLMClient(model)
