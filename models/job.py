from datetime import date

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.database import Base
from models.base_model import BaseModel


class Job(Base, BaseModel):
    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    location: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    job_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    experience: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    salary: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="applied",
        nullable=False
    )

    applied_date: Mapped[date | None] = mapped_column(
        nullable=True
    )

    job_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id"),
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    company = relationship(
        "Company",
        back_populates="jobs"
    )

    user = relationship(
        "User",
        back_populates="jobs"
    )