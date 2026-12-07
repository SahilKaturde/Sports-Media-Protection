from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    app_name:str
    frontend_origin:str

    db_user:str
    db_password:str
    db_port:int
    db_host:str
    db_name:str

    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 15


    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR/".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

@lru_cache
def get_settings()->Settings:
    return Settings()