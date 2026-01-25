from pydantic_settings import BaseSettings

class AppSettings(BaseSettings):
    project_name: str = "Medical-Rag-Production"
    environment: str = "local"

    class Config:
        env_file = ".env"

def get_settings() -> AppSettings:
    return AppSettings()
