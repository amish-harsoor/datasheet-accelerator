from pydantic_settings import BaseSettings
from typing import Literal

class Settings(BaseSettings):
    APP_NAME: str = "Datasheet Accelerator"
    VERSION: str = "0.1.0"
    
    # LLM Configuration
    LLM_PROVIDER: Literal["ollama", "openai", "groq"] = "ollama"
    OLLAMA_MODEL: str = "llama3.2"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    
    # Docling
    USE_DOCLING: bool = True
    
    # Database
    DATABASE_URL: str = "sqlite:///./datasheet.db"
    
    # Similarity threshold for auto-mapping
    SIMILARITY_THRESHOLD: float = 0.75

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()