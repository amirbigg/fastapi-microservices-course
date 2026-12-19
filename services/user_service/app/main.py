from fastapi import FastAPI
from .api.endpoints import health


app = FastAPI(title="User Service", description="User management microservice.", version="1.0.0")

app.include_router(health.router)