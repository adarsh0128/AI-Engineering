import uuid
from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field, HttpUrl, ConfigDict

class Status(StrEnum):
    SAVED = "saved"
    SUBMITTED = "submitted"
    INTERVIEWING = "interviewing"
    OFFERED = "offered"
    REJECTED = "rejected" 

class JobApplicationCreate(BaseModel):
    company_name: str=Field(min_length=1, max_length=255)
    job_title: str=Field(min_length=1, max_length=255)
    job_description: str=Field(min_length=1 , max_length=1000)
    job_url: HttpUrl=Field(max_length=255)
    status: Status =Status.SAVED
    notes: str | None = Field(default=None, max_length=1000)

class JobApplicationUpdate(BaseModel):
    company_name: str | None = Field(default=None, min_length=1, max_length=255)
    job_title: str | None = Field(default=None, min_length=1, max_length=255)
    job_description: str | None = Field(default=None, min_length=1 , max_length=1000)
    job_url: HttpUrl | None = Field(default=None, max_length=255)
    status: Status | None = Field(default=None)
    notes: str | None = Field(default=None, max_length=1000)

class JobApplicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    company_name: str
    job_title: str
    job_description: str
    job_url: str
    status: Status
    notes: str | None
    created_at: datetime
    updated_at: datetime