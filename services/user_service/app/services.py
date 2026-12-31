from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from user_service.app.models.user import User
from user_service.app.core.security import hash_password, verify_password
from user_service.app.repositories import UserRepository
from user_service.app.core.jwt import create_access_token


class UserService:
    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)

    async def create_user(self, user_data: dict) -> User:
        existing_email = await self.repository.get_by_email(user_data["email"])

        if existing_email:
            raise ValueError("Email already exists.")

        existing_username = await self.repository.get_by_username(user_data["username"])

        if existing_username:
            raise ValueError("Username already exists.")

        password = user_data.pop("password")
        user_data["password"] = hash_password(password)

        user = User(**user_data)

        return await self.repository.create(user)

    async def get_users(self) -> list[User]:
        return await self.repository.get_all()

    async def get_user(self, user_id: UUID) -> User | None:
        return await self.repository.get_by_id(user_id)

    async def delete_user(self, user_id: UUID) -> bool:
        user = await self.repository.get_by_id(user_id)

        if user is None:
            return False

        await self.repository.delete(user)
        return True

    async def update_user(self, user_id: UUID, user_data: dict) -> User | None:
        user = await self.repository.get_by_id(user_id)

        if user is None:
            return None

        email = user_data.get("email")
        if email and email != user.email:
            existing = await self.repository.get_by_email(email)
            if existing:
                raise ValueError("Email already exists.")

        username = user_data.get("username")
        if username and username != user.username:
            existing = await self.repository.get_by_username(username)
            if existing:
                raise ValueError("Username already exists.")

        password = user_data.pop("password", None)

        if password:
            user_data["password"] = hash_password(password)

        for field, value in user_data.items():
            setattr(user, field, value)

        return await self.repository.update(user)


class AuthService:
    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)

    async def authenticate_user(self, email: str, password: str):
        user = await self.repository.get_by_email(email)

        if user is None:
            return None

        if not verify_password(password, user.password):
            return None

        if not user.is_active:
            return None

        return user

    def create_token(self, user_id: str) -> str:
        return create_access_token(user_id)
