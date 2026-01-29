from pydantic import BaseSettings
import os

class Settings(BaseSettings):
    DATABASE_URL: str = None

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'  # ensures proper reading of env file

settings = Settings()

# Fallback to Docker env variable if DATABASE_URL not set
if not settings.DATABASE_URL:
    settings.DATABASE_URL = os.getenv("DOCKER_DATABASE_URL")

# Safety check
if not settings.DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")
