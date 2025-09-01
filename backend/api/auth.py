from fastapi import APIRouter, HTTPException
from sqlmodel import select

from backend.core.db import SessionDep
from backend.schemas.user import UserLogin, UserModel, UserCreate
from backend.services.auth import verify_password, hash_password, generate_token

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

@router.post("/login")
async def login(user_login: UserLogin, session: SessionDep):
    
    # Find if user with given email exists
    user = session.exec(select(UserModel).where(UserModel.email == user_login.email)).first()
    if not user:
        return HTTPException(status_code=404, detail="User not found")

    # Check if password is correct
    if verify_password(user_login.password, user.hashed_password):
        return HTTPException(status_code=401, detail="Incorrect password")

    # Return token
    return {"token": generate_token(user_login.model_dump())}


@router.post("/register")
async def register(user_create: UserCreate, session: SessionDep):
    # Check if user with given email already exists
    existing_user = session.exec(select(UserModel).where(UserModel.email == user_create.email)).first()
    if existing_user:
        return HTTPException(status_code=400, detail="User with this email already exists")

    hashed_password = hash_password(user_create.password)
    user = UserModel(hashed_password=hashed_password, **user_create.model_dump())

    # Create new user
    session.add(user)
    session.commit()
    session.refresh(user)

    return {"user": user}
