from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    database_url: str = Field(default="postgresql+psycopg2://postgres:postgres@localhost:5432/org_catalog", alias="DATABASE_URL")
    api_key: str = Field(default="secret123", alias="API_KEY")
    seed_on_startup: bool = Field(default=False, alias="SEED_ON_STARTUP")

    class Config:
        env_file = ".env"

settings = Settings()
