from pydantic_settings import BaseSettings
from pydantic import Field
import os
from typing import Optional


class Settings(BaseSettings):
    # Database
    database_url: str = Field(default="postgresql+asyncpg://postgres:password@localhost:5432/calcom_db", env="DATABASE_URL")
    database_url_sync: str = Field(default="postgresql://postgres:password@localhost:5432/calcom_db", env="DATABASE_URL_SYNC")
    
    # Cal.com API v2
    calcom_api_key: str = Field(default="test_token", env="CALCOM_API_KEY")
    calcom_api_base_url: str = Field(default="https://api.cal.com/v2", env="CALCOM_API_BASE_URL")
    calcom_app_url: str = Field(default="https://app.cal.com", env="CALCOM_APP_URL")
    
    # Cal.com OAuth (for Platform customers)
    calcom_client_id: Optional[str] = Field(default=None, env="CALCOM_CLIENT_ID")
    calcom_client_secret: Optional[str] = Field(default=None, env="CALCOM_CLIENT_SECRET")
    
    # Cal.com Environment
    calcom_environment: str = Field(default="test", env="CALCOM_ENVIRONMENT")  # test or live
    
    # Application
    secret_key: str = Field(default="calcom-secret-key-change-in-production", env="SECRET_KEY")
    algorithm: str = Field(default="HS256", env="ALGORITHM")
    access_token_expire_minutes: int = Field(default=30, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # Environment
    environment: str = Field(default="development", env="ENVIRONMENT")
    debug: bool = Field(default=True, env="DEBUG")
    
    # Logging
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    
    # API Configuration
    api_v1_prefix: str = "/api/v1"
    project_name: str = "Cal.com FastAPI Integration"
    project_version: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
