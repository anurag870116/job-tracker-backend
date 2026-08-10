from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.dependencies import (
    get_db,
    get_current_user,
)

from schemas.job import (
    JobCreate,
    JobUpdate,
    JobResponse,
)

from services.job_service import (
    create_job,
    get_jobs,
    get_job,
    update_job,
    delete_job,
)


router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"],
)


# --------------------------------------------------
# Create Job
# --------------------------------------------------

@router.post(
    "",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_job_api(
    job: JobCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return create_job(
            db=db,
            job_data=job,
            user_id=current_user.id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )


# --------------------------------------------------
# Get All Jobs
# --------------------------------------------------

@router.get(
    "",
    response_model=list[JobResponse],
)
def get_jobs_api(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return get_jobs(
        db=db,
        user_id=current_user.id,
    )


# --------------------------------------------------
# Get Single Job
# --------------------------------------------------

@router.get(
    "/{job_id}",
    response_model=JobResponse,
)
def get_job_api(
    job_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    job = get_job(
        db=db,
        job_id=job_id,
        user_id=current_user.id,
    )

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return job


# --------------------------------------------------
# Update Job
# --------------------------------------------------

@router.put(
    "/{job_id}",
    response_model=JobResponse,
)
def update_job_api(
    job_id: int,
    job_data: JobUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    job = get_job(
        db=db,
        job_id=job_id,
        user_id=current_user.id,
    )

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    try:
        return update_job(
            db=db,
            job=job,
            job_data=job_data,
            user_id=current_user.id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )


# --------------------------------------------------
# Delete Job
# --------------------------------------------------

@router.delete(
    "/{job_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_job_api(
    job_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    job = get_job(
        db=db,
        job_id=job_id,
        user_id=current_user.id,
    )

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    delete_job(
        db=db,
        job=job,
    )

    return None