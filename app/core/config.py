from pathlib import Path

from typing import Literal
from pydantic import Field

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


BASE_DIR = Path(__file__).resolve().parent.parent.parent


ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):
    APP_NAME: str
    APP_DESCRIPTION: str
    APP_SUMMARY: str
    APP_VERSION: str
    APP_DEBUG: bool

    API_VERSION: str

    DATABASE_URL: str

    JWT_SECRET_KEY: str = Field(min_length=32)
    JWT_ALGORITHM: Literal["HS256"]

    ACCESS_TOKEN_EXPIRE_MINUTES: int

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()


OAUTH_SCHEME_TOKEN_URL = f"/api/{settings.API_VERSION}/auth/login"
