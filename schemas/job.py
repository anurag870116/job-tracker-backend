from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class JobCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=2,
        max_length=150
    )

    location: Optional[str] = None

    job_type: Optional[str] = None

    experience: Optional[str] = None

    salary: Optional[str] = None

    status: str = "applied"

    applied_date: Optional[date] = None

    job_url: Optional[str] = None

    description: Optional[str] = None

    company_id: int


class JobUpdate(BaseModel):
    title: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    location: Optional[str] = None

    job_type: Optional[str] = None

    experience: Optional[str] = None

    salary: Optional[str] = None

    status: Optional[str] = None

    applied_date: Optional[date] = None

    job_url: Optional[str] = None

    description: Optional[str] = None

    company_id: Optional[int] = None


class JobResponse(BaseModel):
    id: int

    title: str

    location: Optional[str]

    job_type: Optional[str]

    experience: Optional[str]

    salary: Optional[str]

    status: str

    applied_date: Optional[date]

    job_url: Optional[str]

    description: Optional[str]

    company_id: int

    user_id: int

    model_config = ConfigDict(
        from_attributes=True
    )