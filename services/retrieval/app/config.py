from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


SERVICES_DIR = Path(__file__).resolve().parents[2]
DEFAULT_INDEX_PATH = str(SERVICES_DIR / "ingestion" / "faiss_index")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    cohere_api_key: str
    embed_model: str = Field("embed-english-v3.0", validation_alias="MODEL_NAME")
    index_path: str = DEFAULT_INDEX_PATH
    top_k: int = 4


settings = Settings()

