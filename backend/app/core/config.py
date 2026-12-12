from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    # No default: the app must not start with a guessable signing key.
    jwt_secret: str = Field(min_length=32)


settings = Settings()
