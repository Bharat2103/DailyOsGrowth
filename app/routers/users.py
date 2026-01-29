from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/list", response_model=list[schemas.UserRead])
async def list_users(db: AsyncSession = Depends(get_db)):
    return await crud.get_users(db)

@router.post("/create", response_model=schemas.UserRead)
async def create_user(payload: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_user(db, data=payload.dict())
