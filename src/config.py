from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

class Settings(BaseSettings):
    SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    # Always load .env from the project root (two levels up from this file)
    _BASE_DIR = Path(__file__).resolve().parent

    model_config = SettingsConfigDict(
        env_file=(
            _BASE_DIR / ".env",
            _BASE_DIR / ".env.local",
            _BASE_DIR / ".env.secrets",
        ),
        extra="ignore",
    )

# singleton
settings = Settings()
