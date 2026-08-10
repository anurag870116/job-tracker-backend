from sqlalchemy.orm import Session

from models.job import Job
from models.company import Company
from schemas.job import JobCreate, JobUpdate


def create_job(
    db: Session,
    job_data: JobCreate,
    user_id: int,
) -> Job:
    """
    Create a new job for the logged-in user.
    """

    # Make sure the company belongs to the logged-in user
    company = (
        db.query(Company)
        .filter(
            Company.id == job_data.company_id,
            Company.user_id == user_id,
        )
        .first()
    )

    if company is None:
        raise ValueError(
            "Company not found or does not belong to the current user"
        )

    new_job = Job(
        title=job_data.title,
        location=job_data.location,
        job_type=job_data.job_type,
        experience=job_data.experience,
        salary=job_data.salary,
        status=job_data.status,
        applied_date=job_data.applied_date,
        job_url=job_data.job_url,
        description=job_data.description,
        company_id=job_data.company_id,
        user_id=user_id,
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job


def get_jobs(
    db: Session,
    user_id: int,
):
    """
    Get all jobs belonging to the logged-in user.
    """

    return (
        db.query(Job)
        .filter(
            Job.user_id == user_id
        )
        .order_by(Job.created_at.desc())
        .all()
    )


def get_job(
    db: Session,
    job_id: int,
    user_id: int,
):
    """
    Get one job belonging to the logged-in user.
    """

    return (
        db.query(Job)
        .filter(
            Job.id == job_id,
            Job.user_id == user_id,
        )
        .first()
    )


def update_job(
    db: Session,
    job: Job,
    job_data: JobUpdate,
    user_id: int,
):
    """
    Update a job belonging to the logged-in user.
    """

    # If company_id is being changed, verify the new company
    # belongs to the logged-in user.
    if job_data.company_id is not None:

        company = (
            db.query(Company)
            .filter(
                Company.id == job_data.company_id,
                Company.user_id == user_id,
            )
            .first()
        )

        if company is None:
            raise ValueError(
                "Company not found or does not belong to the current user"
            )

    update_data = job_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(job, key, value)

    db.commit()
    db.refresh(job)

    return job


def delete_job(
    db: Session,
    job: Job,
):
    """
    Delete a job.
    """

    db.delete(job)
    db.commit()