from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI Layered Template"
    DATABASE_URL: str = "sqlite+aiosqlite:///store.db"

    class Config:
        env_file = ".env"


settings = Settings()
