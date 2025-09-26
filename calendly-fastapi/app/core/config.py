from pydantic_settings import BaseSettings
from pydantic import Field
import os
from typing import Optional


class Settings(BaseSettings):
    # Database
    database_url: str = Field(default="postgresql+asyncpg://postgres:password@localhost:5432/calendly_db", env="DATABASE_URL")
    database_url_sync: str = Field(default="postgresql://postgres:password@localhost:5432/calendly_db", env="DATABASE_URL_SYNC")
    
    # Calendly API
    calendly_api_token: str = Field(default="test_token", env="CALENDLY_API_TOKEN")
    calendly_api_base_url: str = Field(default="https://api.calendly.com", env="CALENDLY_API_BASE_URL")
    
    # Application
    secret_key: str = Field(default="a1Oukc-82O_iwboVq9ndEobWjcAajMsKZ2KB1yzbx7c", env="SECRET_KEY")
    algorithm: str = Field(default="HS256", env="ALGORITHM")
    access_token_expire_minutes: int = Field(default=30, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # Environment
    environment: str = Field(default="development", env="ENVIRONMENT")
    debug: bool = Field(default=True, env="DEBUG")
    
    # Logging
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    
    # API Configuration
    api_v1_prefix: str = "/api/v1"
    project_name: str = "Calendly FastAPI Integration"
    project_version: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
