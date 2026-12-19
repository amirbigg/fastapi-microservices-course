from fastapi import APIRouter
from user_service.app.core.config import settings


router = APIRouter()


@router.get("/health")
def health_check():
    return {"service": settings.service_name, "status": "OK"}