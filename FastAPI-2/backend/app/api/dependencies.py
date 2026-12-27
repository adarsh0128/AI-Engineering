from fastapi import Depends, HTTPException, status
from app.models.user import User
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from fastapi.security import OAuth2PasswordBearer
from app.core.security import decode_token
import uuid

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[AsyncSession, Depends(get_db)]) -> User:
    user_id=decode_token(token ,"access")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user= await db.get(User, uuid.UUID(user_id))
    return user

CurrentUser=Annotated[User ,Depends(get_current_user)]