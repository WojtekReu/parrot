from wing.config import Settings


def test_nltk_data_prefix_is_loaded_from_dotenv(tmp_path, monkeypatch):
    monkeypatch.delenv("NLTK_DATA_PREFIX", raising=False)
    dotenv_file = tmp_path / ".env"
    dotenv_file.write_text("NLTK_DATA_PREFIX=/custom/nltk-data\n")

    settings = Settings(_env_file=dotenv_file)

    assert settings.NLTK_DATA_PREFIX == "/custom/nltk-data"