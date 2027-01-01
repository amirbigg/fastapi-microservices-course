from uuid import UUID

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from user_service.app.core.jwt import decode_access_token
from user_service.app.db.session import get_db
from user_service.app.repositories import UserRepository


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials.",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        paylod = decode_access_token(token)
        subject = paylod.get("sub")

        if not subject:
            raise credentials_exception

        user_id = UUID(subject)
    except (jwt.InvalidTokenError, ValueError):
        raise credentials_exception

    repository = UserRepository(db)
    user = await repository.get_by_id(user_id)

    if user is None or not user.is_active:
        raise credentials_exception

    return user
