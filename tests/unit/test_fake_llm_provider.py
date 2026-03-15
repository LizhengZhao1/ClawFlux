from app.llm.providers.fake import FakeLLMClient


def test_fake_llm_provider() -> None:
    client = FakeLLMClient("model-x")
    assert client.generate_text("hi").startswith("[fake:model-x]")
