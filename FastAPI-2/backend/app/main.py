from fastapi import FastAPI , Depends
from app.core.config import settings
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated 
from sqlalchemy import text
from app.api import auth , users , job_applicaation


app = FastAPI(title=settings.app_name)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(job_applicaation.router)

@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker!"}



@app.get("/health")
async def health_check(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status": "healthy" , "database": "connected"}