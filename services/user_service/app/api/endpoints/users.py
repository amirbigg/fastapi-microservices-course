from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from user_service.app.db.session import get_db
from user_service.app.schemas import UserCreate, UserResponse, UserUpdate
from user_service.app.services import UserService


router = APIRouter(prefix="/users") # /api/users/


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED) # /api/users/create
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    service = UserService(db)

    try:
        return await service.create_user(user_data.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc))


@router.get("/", response_model=list[UserResponse])
async def get_users(db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    return await service.get_users()


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: UUID, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    user = await service.get_user(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found.")

    return user


@router.delete("/{user_id}", status_code=204) # No content
async def delete_user(user_id: UUID, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    deleted = await service.delete_user(user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="User not found.")


@router.patch("/{user_id}", response_model=UserResponse)
async def update_user(user_id: UUID, user_data: UserUpdate, db: AsyncSession = Depends(get_db)):
    service = UserService(db)

    try:
        user = await service.update_user(user_id, user_data.model_dump(exclude_unset=True))
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc))

    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    return user
