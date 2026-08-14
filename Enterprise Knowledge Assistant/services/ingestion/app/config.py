from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    cohere_api_key: str
    embed_model: str = Field("embed-english-v3.0", validation_alias="MODEL_NAME")
    chunk_size: int = 800
    chunk_overlap: int = 100
    index_path: str = "faiss_index"
    auth_url: str = "http://127.0.0.1:8001"


settings = Settings()
