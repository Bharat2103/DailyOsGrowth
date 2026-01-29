from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from . import models

async def get_users(db: AsyncSession):
    result = await db.execute(select(models.User))
    return result.scalars().all()

async def create_user(db: AsyncSession, data: dict):
    new_user = models.User(**data)
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user
