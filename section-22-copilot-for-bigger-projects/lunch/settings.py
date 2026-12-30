from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Lunch Club"
    database_url: str = "sqlite:///lunch.db"
    secret_key: SecretStr

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
