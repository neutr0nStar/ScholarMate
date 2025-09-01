from fastapi import APIRouter
from sqlmodel import select

from backend.core.db import SessionDep
from backend.schemas.user import UserModel

router = APIRouter(prefix="/user", tags=["user"])


@router.get("/")
async def get_user(session: SessionDep, skip: int = 0, limit: int = 10):
    statement = select(UserModel).offset(skip).limit(limit)
    result = session.exec(statement).all()
    return {"users": result}
