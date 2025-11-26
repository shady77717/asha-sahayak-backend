from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "ASHA Sahayak API"
    debug: bool = True

    class Config:
        env_file = ".env"


settings = Settings()
