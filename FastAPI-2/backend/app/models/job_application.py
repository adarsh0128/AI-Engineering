import uuid
from datetime import datetime

from sqlalchemy import (
    DateTime,
    String,
    ForeignKey,
    Text,
    func
)

from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class JobApplication(Base):
    __tablename__ = "job_applications"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid7)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    company_name: Mapped[str] = mapped_column(String(255))
    job_title: Mapped[str] = mapped_column(String(255))
    job_description: Mapped[str] = mapped_column(Text)
    job_url: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(50), default="saved")
    notes: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())