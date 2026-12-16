import logging
from pathlib import Path
from typing import Any

from pydantic import Field, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict

DOTENV_FILE = Path(".env")  # .env file in main project directory: parrot/.env


class Settings(BaseSettings):
    VERSION: str = Field("0.0.3")
    PROJECT_NAME: str = Field("Flashcards for books")
    # API should use subdomain for PROJECT_DOMAIN ex. for example.com API should be api.example.com
    PROJECT_DOMAIN: str = Field("localhost")
    # This is for development environment, ex. localhost:8000
    PROJECT_DOMAIN_PORT: int | None = Field(None)
    ENVIRONMENT_TYPE: str = Field("dev")
    SSL_ENABLED: bool = Field(False)
    SECRET_KEY: str | None = Field(None)
    POSTGRES_USER: str = Field("postgres")
    POSTGRES_PASSWORD: str = Field("postgres")
    POSTGRES_DBNAME: str = Field("postgres")
    POSTGRES_HOST: str = Field("parrot-db-1")
    POSTGRES_PORT: int | str = Field("5432")
    POSTGRES_ECHO: bool = Field(False)
    POSTGRES_POOL_SIZE: int = Field(10)
    POSTGRES_URI: str = Field("")
    ASYNC_POSTGRES_URI: PostgresDsn | None = None

    # minutes after which the user will be logged out
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(1440)

    # configs for external tools:
    # Url to pons dictionary API
    API_URL: str = Field("https://api.pons.com/v1/dictionary")
    # To obtain access to PONS API go to https://en.pons.com/p/online-dictionary/developers/api
    # register using your name and email. Then get key from
    # https://en.pons.com/open_dict/public_api/secret
    # Secret key for PONS dictionary
    PONS_SECRET_KEY: str = Field("")
    API_LOGS_PATH: str = Field("pons_api.log")
    TRANSLATION_API_URL: str = Field("http://127.0.0.1:8081/v1/chat/completions")

    # Configuration vocabulary container
    INSTALL_NLTK_LIBRARIES: bool = Field(False)
    NLTK_DATA_PATH: str = Field("/usr/local/share/nltk_data")
    NLTK_DATA_PREFIX: str = Field("/usr/local/share/nltk_data")
    VOCABULARY_HOST: str = Field("parrot-vocabulary-1")
    VOCABULARY_PORT: int = Field(2630)
    VOCABULARY_BASE: str = Field("../../data/vocabulary.pkl")
    VOCABULARY_CONNECTIONS_NUMBER: int = Field(1)

    # setting dictionary English to Polish, unix command: dict -D
    DICTIONARY_HOST: str = Field("parrot-dict-1")
    DICTIONARY_PORT: int = Field(2628)
    DICTIONARY_VOCABULARY: str = "fd-eng-pol"
    DICTIONARY_DEFINITION_KEY: str = "definition"

    # User data directory
    USER_DATA_DIR: str = Field("data/users")
    # User directory name is user_{id}, ex. data/users/user_123
    USER_DATA_PREFIX: str = Field("user_")

    LOGGING_LEVEL: int = logging.INFO
    model_config = SettingsConfigDict(env_file=DOTENV_FILE)

    def assemble_user_data_dir(self) -> Path:
        return Path(self.USER_DATA_DIR).expanduser().resolve()


def assemble_db_connection(v: str | None = None, values: dict[str, Any] = None) -> Any:
    if isinstance(v, str):
        return v

    return PostgresDsn.build(
        scheme="postgresql+asyncpg",
        username=values.get("POSTGRES_USER"),
        password=values.get("POSTGRES_PASSWORD"),
        host=values.get("POSTGRES_HOST"),
        port=int(values.get("POSTGRES_PORT")),
        path=values.get("POSTGRES_DBNAME"),
    )


settings = Settings()
if settings.POSTGRES_URI:
    settings.ASYNC_POSTGRES_URI = assemble_db_connection(v=settings.POSTGRES_URI)
else:
    settings.ASYNC_POSTGRES_URI = assemble_db_connection(values=settings.model_dump())
