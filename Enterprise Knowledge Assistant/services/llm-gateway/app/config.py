from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    model_name: str = "command-a-03-2025"
    cohere_api_key: str
    temperature: float = 0.1


settings = Settings()

