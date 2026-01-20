from pathlib import Path, PosixPath
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from yarl import URL
from enum import Enum


class LogLevel(str, Enum):
    NOTSET = "NOTSET"
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    FATAL = "FATAL"

class Settings(BaseSettings):
    DIRECTORY: PosixPath = Path(__file__).resolve().parent.parent

    PROJECT_TITLE: str
    FAST_API_PORT: int
    FAST_API_PREFIX: str

    log_level: LogLevel = LogLevel.INFO

    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str

    auth_jwt: AuthJWT = AuthJWT()

    @property
    def db_url(self) -> URL:
        return URL.build(
            scheme="postgresql+asyncpg",
            host=self.POSTGRES_HOST,
            port=self.POSTGRES_PORT,
            user=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            path=f"/{self.POSTGRES_DB}",
        )
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )
settings = Settings()