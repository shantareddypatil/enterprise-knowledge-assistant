from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    retrieval_url: str = "http://127.0.0.1:8004"
    llm_gateway_url: str = "http://127.0.0.1:8002"
    auth_url: str = "http://127.0.0.1:8001"


settings = Settings()
