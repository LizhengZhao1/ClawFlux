from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Local AI Personal Assistant"
    database_url: str = "sqlite:///./mobile_agent.db"
    llm_provider: str = "fake"
    llm_model: str = "mock-model"
    llm_api_key: str = ""
    llm_base_url: str = ""
    llm_timeout_seconds: int = 30
    llm_temperature: float = 0.2
    llm_max_tokens: int = 1024
    llm_planner_model: str | None = None
    llm_generator_model: str | None = None
    llm_verifier_model: str | None = None
    llm_summarizer_model: str | None = None

    model_config = SettingsConfigDict(env_file=".env", env_prefix="MAOS_")


settings = Settings()
