from sqlalchemy.orm import Session

from models.company import Company
from schemas.company import CompanyCreate, CompanyUpdate


def create_company(
    db: Session,
    company: CompanyCreate,
    user_id: int,
) -> Company:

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
    company_id: int,
    company: CompanyUpdate,
    user_id: int,
):

    existing_company = get_company(
        db,
        company_id,
        user_id,
    )

    if existing_company is None:
        return None

    update_data = company.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_company, key, value)

    db.commit()
    db.refresh(existing_company)

    return existing_company


def delete_company(
    db: Session,
    company_id: int,
    user_id: int,
):

    existing_company = get_company(
        db,
        company_id,
        user_id,
    )

    if existing_company is None:
        return False

    db.delete(existing_company)
    db.commit()

    return True