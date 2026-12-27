import uuid
from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)
from sqlalchemy import select

from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.job_application import (
    JobApplicationCreate,
    JobApplicationOut
)
from app.models.job_application import JobApplication

from app.db.session import get_db
from app.core.security import decode_token
from app.models.user import User
from app.api.dependencies import CurrentUser

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
router=APIRouter(prefix="/applications", tags=["Job Applications"])

@router.post("",response_model=JobApplicationOut , status_code=status.HTTP_201_CREATED)
async def create_application(
  application_in: JobApplicationCreate,
  current_user : CurrentUser ,
  db: Annotated[AsyncSession, Depends(get_db)]
):
  application=JobApplication(
    user_id=current_user.id,
    company_name=application_in.company_name,
    job_title=application_in.job_title,
    job_description=application_in.job_description,
    job_url=str(application_in.job_url),
    status=application_in.status,
    notes=application_in.notes
  )
  db.add(application)
  await db.commit()
  await db.refresh(application)
  return application


@router.get("",response_model=list[JobApplicationOut])
async def list_applications(current_user : CurrentUser ,
  db: Annotated[AsyncSession, Depends(get_db)]):
  result=await db.execute(
    select(JobApplication).where(JobApplication.user_id==current_user.id)
  )
  return result.scalars().all()