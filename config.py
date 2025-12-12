from pydantic import BaseSettings

class Settings(BaseSettings):
    mongo_uri: str
    master_db: str = "master_db"
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    jwt_expires_minutes: int = 1440

    class Config:
        env_file = ".env"

settings = Settings()
