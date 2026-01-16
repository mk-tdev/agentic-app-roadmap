"""
Shared Ollama Cloud Configuration
Used across all learning examples - Now with Pydantic Settings!
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from langchain_openai import ChatOpenAI
from functools import lru_cache


class OllamaSettings(BaseSettings):
    """
    Ollama Cloud configuration loaded from environment variables
    Automatically reads from .env file if present
    """
    
    # Ollama Cloud Configuration
    ollama_base_url: str = Field(
        default="https://cloud.ollamahq.com/v1",
        description="Ollama Cloud API base URL"
    )
    
    ollama_api_key: str = Field(
        default="your-ollama-cloud-api-key-here",
        description="Your Ollama Cloud API key"
    )
    
    # Model Configuration
    default_model: str = Field(
        default="llama3.1:8b",
        description="Default model to use"
    )
    
    default_temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="Default temperature for LLM responses"
    )
    
    # Pydantic settings configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


@lru_cache()
def get_settings() -> OllamaSettings:
    """
    Get cached settings instance
    Using lru_cache ensures settings are loaded only once
    """
    return OllamaSettings()


def get_ollama_llm(
    model: str | None = None,
    temperature: float | None = None,
    streaming: bool = False
) -> ChatOpenAI:
    """
    Get configured Ollama Cloud LLM instance
    
    Args:
        model: Model name (default: from settings)
        temperature: Sampling temperature (default: from settings)
        streaming: Enable streaming responses
        
    Returns:
        Configured ChatOpenAI instance for Ollama Cloud
        
    Example:
        >>> llm = get_ollama_llm()
        >>> response = llm.invoke("Hello!")
    """
    settings = get_settings()
    
    return ChatOpenAI(
        model=model or settings.default_model,
        base_url=settings.ollama_base_url,
        api_key=settings.ollama_api_key,
        temperature=temperature if temperature is not None else settings.default_temperature,
        streaming=streaming
    )


# Convenience: Export settings for direct access if needed
settings = get_settings()

# Alternative models you can try (set in .env as DEFAULT_MODEL):
# - llama3.1:70b (larger, more capable)
# - llama3.2:3b (smaller, faster)
# - qwen2.5:7b (good for coding)
# - mistral:7b (good general purpose)
