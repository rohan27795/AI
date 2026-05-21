"""Shared configuration using Pydantic Settings."""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # OpenAI
    OPENAI_API_KEY: str

    # Database
    POSTGRES_URL: str

    # Cache
    REDIS_URL: str

    # Kafka
    KAFKA_BROKER: str

    # Pinecone
    PINECONE_API_KEY: str

    # Twilio
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str

    # JWT
    JWT_SECRET: str

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    return Settings()