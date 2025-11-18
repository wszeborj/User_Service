"""
POST   /api/v1/users
GET    /api/v1/users/{user_id}
GET    /api/v1/users/auth0/{id}
GET    /api/v1/users
GET    /api/v1/users/role/{role}
PUT    /api/v1/users/{user_id}
DELETE /api/v1/users/{user_id}
"""
from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from ....db.session import get_db
from ....schemas.user import UserCreate, UserResponse, UserUpdate
from ....services import user_service

router = APIRouter()


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> UserResponse:
    return await user_service.create_user(db, user_data)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> UserResponse:
    return await user_service.get_user_by_id(db, user_id)


@router.get("/auth0/{auth0_id}", response_model=UserResponse)
async def get_user_by_auth0_id(
    auth0_id: str,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> UserResponse:
    return await user_service.get_user_by_auth0_id(db, auth0_id)


@router.get("", response_model=list[UserResponse])
async def get_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Annotated[AsyncSession, Depends(get_db)] = None
) -> list[UserResponse]:
    return await user_service.get_users(db, skip, limit)


@router.get("/role/{role}", response_model=list[UserResponse])
async def get_users_by_role(
    role: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Annotated[AsyncSession, Depends(get_db)] = None
) -> list[UserResponse]:
    return await user_service.get_users_by_role(db, role, skip, limit)


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> UserResponse:
    return await user_service.update_user(db, user_id, user_data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> None:
    await user_service.delete_user(db, user_id)