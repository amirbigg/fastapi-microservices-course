from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from user_service.app.core.config import settings
from user_service.app.db.session import get_db


router = APIRouter() # /api/health


@router.get("/health")
def health_check():
    return {"service": settings.service_name, "status": "OK"}


@router.get("/health/database")
async def database_health_check(db: AsyncSession = Depends(get_db)):
    try:
        await db.execute(text("SELECT 1"))
        return {"service": settings.service_name, "status": "OK", "database":"connected"}
    except Exception:
        raise HTTPException(status_code=503, detail={"status": "not_ok", "database":"disconnected"})
