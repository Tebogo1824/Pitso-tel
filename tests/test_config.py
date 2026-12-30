from pitso_tel.config import Settings


def test_settings_read_environment_variables(monkeypatch) -> None:
    monkeypatch.setenv("PITSO_TEL_APP_NAME", "Test API")
    monkeypatch.setenv("PITSO_TEL_ENVIRONMENT", "testing")

    settings = Settings()

    assert settings.app_name == "Test API"
    assert settings.environment == "testing"
