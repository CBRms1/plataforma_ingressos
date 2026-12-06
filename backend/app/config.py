from typing import Literal
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, SecretStr

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
    secret_key: SecretStr = Field(..., min_length=32)
    
    algorithm: Literal["HS256", "HS384", "HS512", "RS256"] = "HS256"
    
    access_token_expire_minutes: int = Field(default=30, gt=0, le=1440)
    
@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()