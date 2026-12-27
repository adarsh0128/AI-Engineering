from typing import Annotated
import uuid

from fastapi import APIRouter , Depends , status , HTTPException
from app.schemas.user import  UserOut
from fastapi.security import OAuth2PasswordBearer
from app.core.security import decode_token
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User
from app.api.dependencies import CurrentUser

router = APIRouter(prefix="/users", tags=["users"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.get("/me", response_model=UserOut)
async def get_my_profile(current_user: CurrentUser):
    return current_user