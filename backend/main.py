import os
from fastapi import FastAPI

from backend.core.db import create_db_and_tables
from backend.core.settings import settings
from backend.api import auth, user, paper

app = FastAPI()

# File uploading
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)


@app.on_event("startup")
def on_startup():
    """Initialize database upon startup"""
    create_db_and_tables()


@app.get("/")
async def root():
    return {"message": "Hello World"}


app.include_router(auth.router)
app.include_router(user.router)
app.include_router(paper.router)
