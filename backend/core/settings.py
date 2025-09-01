from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database
    DB_URL: str = "sqlite:///test.db"

    # Auth
    SECRET_KEY: str = "secret"

    # File upload
    UPLOAD_DIR: str = "uploads"


settings = Settings()
