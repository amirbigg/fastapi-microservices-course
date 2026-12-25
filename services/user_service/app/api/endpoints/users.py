from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from user_service.app.db.session import get_db
from user_service.app.schemas import UserCreate, UserResponse
from user_service.app.models.user import User
from user_service.app.core.security import hash_password


router = APIRouter(prefix="/users") # /api/users/


@router.post("/create", response_model=UserResponse, status_code=201) # /api/users/create
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    user_dict = user_data.model_dump()
    password = user_dict.pop("password")
    user_dict["password"] = hash_password(password)

    user = User(**user_dict)

    try:
        db.add(user)
        await db.commit()
        await db.refresh(user)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="Email or Username already exists.")

    return user
