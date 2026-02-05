from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openai_api_key: str

    embedding_model: str = "text-embedding-3-small"
    generation_model: str = "gpt-4o-mini"
    embedding_dim: int = 1536

    database_url: str = "postgresql://postgres:postgres@postgres:5432/rag"
    redis_url: str = "redis://redis:6379/0"

    chunk_tokens: int = 220
    chunk_overlap: int = 40
    top_k: int = 4
    data_dir: str = "/data"


@lru_cache
def get_settings() -> Settings:
    return Settings()
