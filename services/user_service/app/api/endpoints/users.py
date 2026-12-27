from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from user_service.app.db.session import get_db
from user_service.app.schemas import UserCreate, UserResponse, UserUpdate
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


@router.get("/all", response_model=list[UserResponse])
async def get_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).order_by(User.created.desc()))
    return result.scalars()


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: UUID, db: AsyncSession = Depends(get_db)):
    user = await db.execute(select(User).where(User.id == user_id))

    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    return user.scalar_one_or_none()


@router.delete("/{user_id}", status_code=204) # No content
async def delete_user(user_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id==user_id))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    await db.delete(user)
    await db.commit()

    return None


@router.patch("/{user_id}", response_model=UserResponse)
async def update_user(user_id: UUID, user_data: UserUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id==user_id))
    user = result.scalar_one_or_none()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found.")

    user_dict = user_data.model_dump(exclude_unset=True)

    email = user_dict.get("email")

    if email is not None and email != user.email:
        result = await db.execute(select(User).where(User.email==email))
        existing = result.scalar_one_or_none()

        if existing:
            raise HTTPException(status_code=409, detail="Email already exists.")

    username = user_dict.get("username")

    if user is not None and username != user.username:
        result = await db.execute(select(User).where(User.username==username))
        existing = result.scalar_one_or_none()

        if existing:
            raise HTTPException(status_code=409, detail="Username already exists.")

    password = user_dict.pop("password", None)

    if password:
        user_dict["password"] = hash_password(password)

    for field, value in user_dict.items():
        setattr(user, field, value)

    try:
        await db.commit()
        await db.refresh(user)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="Email/Username already exists.")

    return user
