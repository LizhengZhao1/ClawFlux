from app.core.config import Settings


def test_llm_config_loading() -> None:
    settings = Settings(
        llm_provider="fake",
        llm_model="mock-model",
        llm_timeout_seconds=10,
        llm_planner_model="planner-model",
    )
    assert settings.llm_provider == "fake"
    assert settings.llm_planner_model == "planner-model"
