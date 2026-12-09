from translation_pipeline.config import load_settings


def test_defaults(monkeypatch):
    for var in ("TP_TRANSLATION_MODEL", "TP_MAX_CHUNK_TOKENS"):
        monkeypatch.delenv(var, raising=False)
    settings = load_settings()
    assert settings.translation_model == "claude-haiku-5-5"
    assert settings.max_chunk_tokens <= 4000


def test_env_override(monkeypatch):
    monkeypatch.setenv("TP_TARGET_LANG", "French")
    monkeypatch.setenv("TP_MAX_ATTEMPTS", "2")
    settings = load_settings()
    assert settings.target_lang == "French"
    assert settings.max_attempts == 2


def test_api_key_not_printed(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test-123")
    assert "sk-test-123" not in repr(load_settings())