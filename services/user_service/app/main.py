from fastapi import FastAPI
from .api.endpoints import health, users, auth
from user_service.app.core.config import settings


app = FastAPI(title=settings.service_name, description="User management microservice.", version="1.0.0")

app.include_router(health.router, prefix=settings.api_prefix)
app.include_router(users.router, prefix=settings.api_prefix)
app.include_router(auth.router, prefix=settings.api_prefix)