from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    service_name: str = "user-service"
    api_prefix: str = "/api"


settings = Settings()
