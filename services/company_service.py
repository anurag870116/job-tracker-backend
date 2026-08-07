from sqlalchemy.orm import Session

from models.company import Company
from schemas.company import CompanyCreate, CompanyUpdate


def create_company(
    db: Session,
    company: CompanyCreate,
    user_id: int,
) -> Company:
    """
    Create a new company.
    """

    new_company = Company(
        name=company.name,
        website=company.website,
        industry=company.industry,
        location=company.location,
        description=company.description,
        user_id=user_id,
    )

    db.add(new_company)
    db.commit()
    db.refresh(new_company)

    return new_company


def get_companies(
    db: Session,
    user_id: int,
):
    """
    Get all companies for a user.
    """

    return (
        db.query(Company)
        .filter(Company.user_id == user_id)
        .all()
    )


def get_company(
    db: Session,
    company_id: int,
    user_id: int,
):
    """
    Get a single company.
    """

    return (
        db.query(Company)
        .filter(
            Company.id == company_id,
            Company.user_id == user_id,
        )
        .first()
    )


def update_company(
    db: Session,
    company: Company,
    company_data: CompanyUpdate,
):
    """
    Update a company.
    """

    update_data = company_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(company, key, value)

    db.commit()
    db.refresh(company)

    return company


def delete_company(
    db: Session,
    company: Company,
):
    """
    Delete a company.
    """

    db.delete(company)
    db.commit()