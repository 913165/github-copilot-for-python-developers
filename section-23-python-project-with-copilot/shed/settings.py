from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///shed.db"
    secret_key: SecretStr
    loan_days: int = 14
    max_loans: int = 3

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
