from collections.abc import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.user import User
from ..schemas.user import UserCreate, UserUpdate


async def create_user(db: AsyncSession, user: UserCreate) -> User:
    create_data = user.model_dump()

    if "role" in create_data and create_data["role"]:
        create_data["role"] = create_data["role"].value

    db_user = User(**create_data)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user


async def get_user(db: AsyncSession, user_id: int) -> User | None:
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_user_by_auth0_id(db: AsyncSession, auth0_id: str) -> User | None:
    stmt = select(User).where(User.auth0_id == auth0_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_user_by_username(db: AsyncSession, username: str) -> User | None:
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    stmt = select(User).where(User.email == email)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_users(
        db: AsyncSession, skip: int = 0, limit: int = 100
) -> Sequence[User]:
    stmt = select(User).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()


async def get_users_count(db: AsyncSession) -> int:
    stmt = select(func.count()).select_from(User)
    result = await db.execute(stmt)
    return result.scalar() or 0


async def get_users_by_role(
        db: AsyncSession, role: str, skip: int = 0, limit: int = 100
) -> Sequence[User]:
    stmt = select(User).where(User.role == role).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()


async def update_user(
        db: AsyncSession, user_id: int, user_update: UserUpdate
) -> User | None:
    db_user = await get_user(db, user_id)
    if not db_user:
        return None

    update_data = user_update.model_dump(exclude_unset=True)

    if "role" in update_data and update_data["role"]:
        update_data["role"] = update_data["role"].value

    for field, value in update_data.items():
        setattr(db_user, field, value)

    await db.commit()
    await db.refresh(db_user)
    return db_user


async def delete_user(db: AsyncSession, user_id: int) -> bool:
    db_user = await get_user(db, user_id)
    if not db_user:
        return False

    await db.delete(db_user)
    await db.commit()
    return True


async def deactivate_user(db: AsyncSession, user_id: int) -> User | None:
    db_user = await get_user(db, user_id)
    if not db_user:
        return None

    db_user.is_active = False
    await db.commit()
    await db.refresh(db_user)
    return db_user


async def activate_user(db: AsyncSession, user_id: int) -> User | None:
    db_user = await get_user(db, user_id)
    if not db_user:
        return None

    db_user.is_active = True
    await db.commit()
    await db.refresh(db_user)
    return db_user