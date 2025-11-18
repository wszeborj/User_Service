from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..crud import user as crud_user
from ..schemas.user import UserCreate, UserResponse, UserUpdate


async def create_user(db: AsyncSession, user_data: UserCreate) -> UserResponse:
    existing_user = await crud_user.get_user_by_auth0_id(db, user_data.auth0_id)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this Auth0 ID already exists"
        )

    existing_username = await crud_user.get_user_by_username(db, user_data.username)
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )

    existing_email = await crud_user.get_user_by_email(db, user_data.email)
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    user = await crud_user.create_user(db, user_data)
    return UserResponse.model_validate(user)


async def get_user_by_id(db: AsyncSession, user_id: int) -> UserResponse:
    user = await crud_user.get_user(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return UserResponse.model_validate(user)


async def get_user_by_auth0_id(db: AsyncSession, auth0_id: str) -> UserResponse:
    user = await crud_user.get_user_by_auth0_id(db, auth0_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return UserResponse.model_validate(user)


async def get_users(
        db: AsyncSession,
        skip: int = 0,
        limit: int = 100
) -> list[UserResponse]:
    users = await crud_user.get_users(db, skip, limit)
    return [UserResponse.model_validate(user) for user in users]


async def update_user(
        db: AsyncSession,
        user_id: int,
        user_data: UserUpdate
) -> UserResponse:
    user = await crud_user.update_user(db, user_id, user_data)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return UserResponse.model_validate(user)


async def delete_user(db: AsyncSession, user_id: int) -> None:
    deleted = await crud_user.delete_user(db, user_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )


async def get_users_by_role(
        db: AsyncSession,
        role: str,
        skip: int = 0,
        limit: int = 100
) -> list[UserResponse]:
    users = await crud_user.get_users_by_role(db, role, skip, limit)
    return [UserResponse.model_validate(user) for user in users]