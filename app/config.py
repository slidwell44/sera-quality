from pydantic import BaseModel
from pydantic_settings import BaseSettings


class PostgresSettings(BaseSettings):
    host: str
    port: int
    user: str
    password: str
    database: str

    class Config:
        env_file = ".env"


class Settings(BaseModel):
    postgres: PostgresSettings
