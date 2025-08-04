from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Database settings
    database_url: str = "sqlite:///./org_hierarchy.db"
    
    # API settings
    api_title: str = "Organizational Hierarchy API"
    api_version: str = "1.0.0"
    api_description: str = "A production-ready API for managing organizational hierarchies"
    
    # Logging settings
    log_level: str = "INFO"
    log_format: str = "json"
    
    # Security settings
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS settings
    allowed_origins: list = ["*"]
    allowed_methods: list = ["*"]
    allowed_headers: list = ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings() 