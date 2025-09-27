# QRTracker Enhanced Railway System - Configuration
# Smart India Hackathon 2025

import os
from typing import List, Optional
from pydantic import BaseSettings, Field, validator
import secrets

class Settings(BaseSettings):
    """Application settings and configuration"""

    # Application settings
    PROJECT_NAME: str = "QRTracker Enhanced Railway Management System"
    VERSION: str = "2.0.0"
    ENVIRONMENT: str = Field(default="development", env="ENVIRONMENT")
    DEBUG: bool = Field(default=False, env="DEBUG")
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    WORKERS: int = Field(default=4, env="MAX_WORKERS")

    # Security settings
    SECRET_KEY: str = Field(default_factory=lambda: secrets.token_urlsafe(32), env="SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=30, env="REFRESH_TOKEN_EXPIRE_DAYS")
    ALLOWED_HOSTS: List[str] = Field(default=["*"], env="ALLOWED_HOSTS")
    CORS_ORIGINS: List[str] = Field(default=["*"], env="CORS_ORIGINS")

    # Database settings - PostgreSQL
    POSTGRES_HOST: str = Field(default="localhost", env="POSTGRES_HOST")
    POSTGRES_PORT: int = Field(default=5432, env="POSTGRES_PORT")
    POSTGRES_USER: str = Field(default="postgres", env="POSTGRES_USER")
    POSTGRES_PASSWORD: str = Field(default="railway_secure_2024", env="POSTGRES_PASSWORD")
    POSTGRES_DB: str = Field(default="qrtracker_railway", env="POSTGRES_DB")

    # Database settings - MongoDB
    MONGODB_HOST: str = Field(default="localhost", env="MONGODB_HOST")
    MONGODB_PORT: int = Field(default=27017, env="MONGODB_PORT")
    MONGODB_DB: str = Field(default="qrtracker_analytics", env="MONGODB_DB")
    MONGODB_USER: str = Field(default="admin", env="MONGODB_USER")
    MONGODB_PASSWORD: str = Field(default="railway_mongo_2024", env="MONGODB_PASSWORD")

    # Redis settings
    REDIS_HOST: str = Field(default="localhost", env="REDIS_HOST")
    REDIS_PORT: int = Field(default=6379, env="REDIS_PORT")
    REDIS_PASSWORD: Optional[str] = Field(default="railway_redis_2024", env="REDIS_PASSWORD")
    REDIS_DB: int = Field(default=0, env="REDIS_DB")

    # External service URLs
    QR_SERVICE_URL: str = Field(default="http://localhost:3000", env="QR_SERVICE_URL")
    AI_ML_SERVICE_URL: str = Field(default="http://localhost:8001", env="AI_SERVICE_URL")
    INTEGRATION_SERVICE_URL: str = Field(default="http://localhost:4000", env="INTEGRATION_SERVICE_URL")

    # External API integrations
    UDM_BASE_URL: str = Field(default="https://www.ireps.gov.in/udm/api", env="UDM_BASE_URL")
    TMS_BASE_URL: str = Field(default="https://www.iricen.gov.in/tms/api", env="TMS_BASE_URL")
    IREPS_BASE_URL: str = Field(default="https://www.ireps.gov.in/api", env="IREPS_BASE_URL")
    UDM_API_KEY: Optional[str] = Field(default=None, env="UDM_API_KEY")
    TMS_API_KEY: Optional[str] = Field(default=None, env="TMS_API_KEY")
    IREPS_API_KEY: Optional[str] = Field(default=None, env="IREPS_API_KEY")

    # Railway specific configuration
    RAILWAY_ZONES: List[str] = [
        "CR",   # Central Railway
        "ER",   # Eastern Railway
        "ECR",  # East Central Railway
        "ECoR", # East Coast Railway
        "NR",   # Northern Railway
        "NCR",  # North Central Railway
        "NFR",  # Northeast Frontier Railway
        "NWR",  # North Western Railway
        "SR",   # Southern Railway
        "SCR",  # South Central Railway
        "SER",  # South Eastern Railway
        "SECR", # South East Central Railway
        "SWR",  # South Western Railway
        "WR",   # Western Railway
        "WCR",  # West Central Railway
        "NER",  # North Eastern Railway
        "SCoR"  # South Coast Railway
    ]

    DEFAULT_RAILWAY_ZONE: str = Field(default="CR", env="DEFAULT_RAILWAY_ZONE")

    # Component types
    COMPONENT_TYPES: List[str] = ["elasticclip", "liner", "railpad", "sleeper"]

    # Annual procurement volumes (in numbers)
    ANNUAL_PROCUREMENT: dict = {
        "elasticclip": 100000000,  # 10 crore
        "liner": 50000000,         # 5 crore
        "railpad": 85000000,       # 8.5 crore
        "sleeper": 3000000         # 30 lakh
    }

    # File storage settings
    UPLOAD_DIR: str = Field(default="uploads", env="UPLOAD_DIR")
    QR_STORAGE_DIR: str = Field(default="uploads/qr", env="QR_STORAGE_DIR")
    MAX_FILE_SIZE: int = Field(default=10 * 1024 * 1024, env="MAX_FILE_SIZE")  # 10MB
    ALLOWED_FILE_TYPES: List[str] = [".jpg", ".jpeg", ".png", ".pdf", ".csv", ".xlsx"]

    # QR Code settings
    QR_DEFAULT_SIZE: int = Field(default=512, env="QR_DEFAULT_SIZE")
    QR_ERROR_CORRECTION: str = Field(default="H", env="QR_ERROR_CORRECTION")
    QR_FORMAT: str = Field(default="PNG", env="QR_FORMAT")
    LASER_MARKING_ENABLED: bool = Field(default=True, env="LASER_MARKING_ENABLED")

    # AI/ML settings
    PREDICTION_BATCH_SIZE: int = Field(default=32, env="PREDICTION_BATCH_SIZE")
    HIGH_RISK_THRESHOLD: float = Field(default=0.8, env="HIGH_RISK_THRESHOLD")
    MEDIUM_RISK_THRESHOLD: float = Field(default=0.6, env="MEDIUM_RISK_THRESHOLD")
    ANOMALY_THRESHOLD: float = Field(default=0.7, env="ANOMALY_THRESHOLD")
    MODEL_UPDATE_INTERVAL: int = Field(default=86400, env="MODEL_UPDATE_INTERVAL")  # 24 hours

    # Performance settings
    MAX_CONCURRENT_REQUESTS: int = Field(default=100, env="MAX_CONCURRENT_REQUESTS")
    REQUEST_TIMEOUT: int = Field(default=30, env="REQUEST_TIMEOUT")
    DATABASE_POOL_SIZE: int = Field(default=20, env="DATABASE_POOL_SIZE")
    CACHE_TTL: int = Field(default=3600, env="CACHE_TTL")  # 1 hour

    # Rate limiting
    RATE_LIMIT_ENABLED: bool = Field(default=True, env="RATE_LIMIT_ENABLED")
    RATE_LIMIT_REQUESTS: int = Field(default=100, env="RATE_LIMIT_REQUESTS")
    RATE_LIMIT_WINDOW: int = Field(default=60, env="RATE_LIMIT_WINDOW")  # seconds

    # Monitoring and health checks
    HEALTH_CHECK_INTERVAL: int = Field(default=30, env="HEALTH_CHECK_INTERVAL")
    METRICS_ENABLED: bool = Field(default=True, env="METRICS_ENABLED")

    # Notification settings
    EMAIL_ENABLED: bool = Field(default=False, env="EMAIL_ENABLED")
    SMS_ENABLED: bool = Field(default=False, env="SMS_ENABLED")
    WEBHOOK_ENABLED: bool = Field(default=True, env="WEBHOOK_ENABLED")

    @validator("RAILWAY_ZONES")
    def validate_railway_zones(cls, v):
        if not v or len(v) == 0:
            raise ValueError("At least one railway zone must be configured")
        return v

    @validator("DEFAULT_RAILWAY_ZONE")
    def validate_default_zone(cls, v, values):
        if "RAILWAY_ZONES" in values and v not in values["RAILWAY_ZONES"]:
            raise ValueError("Default railway zone must be in the list of railway zones")
        return v

    @validator("COMPONENT_TYPES")
    def validate_component_types(cls, v):
        required_types = ["elasticclip", "liner", "railpad", "sleeper"]
        if not all(t in v for t in required_types):
            raise ValueError(f"All component types must be configured: {required_types}")
        return v

    @property
    def postgres_url(self) -> str:
        """Get PostgreSQL connection URL"""
        return (
            f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    @property
    def mongodb_url(self) -> str:
        """Get MongoDB connection URL"""
        return (
            f"mongodb://{self.MONGODB_USER}:{self.MONGODB_PASSWORD}"
            f"@{self.MONGODB_HOST}:{self.MONGODB_PORT}/{self.MONGODB_DB}?authSource=admin"
        )

    @property
    def redis_url(self) -> str:
        """Get Redis connection URL"""
        password_part = f":{self.REDIS_PASSWORD}@" if self.REDIS_PASSWORD else ""
        return f"redis://{password_part}{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"

    class Config:
        env_file = ".env"
        case_sensitive = True

# Create global settings instance
settings = Settings()

# Environment-specific configurations
if settings.ENVIRONMENT == "production":
    settings.DEBUG = False
    settings.LOG_LEVEL = "INFO"
elif settings.ENVIRONMENT == "staging":
    settings.DEBUG = False
    settings.LOG_LEVEL = "DEBUG"
elif settings.ENVIRONMENT == "development":
    settings.DEBUG = True
    settings.LOG_LEVEL = "DEBUG"
    settings.CORS_ORIGINS = ["*"]
    settings.ALLOWED_HOSTS = ["*"]
