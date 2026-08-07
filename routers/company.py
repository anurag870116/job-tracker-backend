from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.dependencies import get_db
from schemas.company import (
    CompanyCreate,
    CompanyUpdate,
    CompanyResponse,
)
from services.company_service import (
    create_company,
    get_companies,
    get_company,
    update_company,
    delete_company,
)

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)

# Temporary user id until JWT protected routes are implemented
TEMP_USER_ID = 1


@router.post(
    "",
    response_model=CompanyResponse,
    status_code=status.HTTP_201_CREATED
)
def create_company_api(
    company: CompanyCreate,
    db: Session = Depends(get_db),
):
    return create_company(
        db=db,
        company=company,
        user_id=TEMP_USER_ID,
    )


@router.get(
    "",
    response_model=list[CompanyResponse]
)
def get_all_companies(
    db: Session = Depends(get_db),
):
    return get_companies(
        db=db,
        user_id=TEMP_USER_ID,
    )


@router.get(
    "/{company_id}",
    response_model=CompanyResponse
)
def get_company_api(
    company_id: int,
    db: Session = Depends(get_db),
):
    company = get_company(
        db=db,
        company_id=company_id,
        user_id=TEMP_USER_ID,
    )

    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return company


@router.put(
    "/{company_id}",
    response_model=CompanyResponse
)
def update_company_api(
    company_id: int,
    company_data: CompanyUpdate,
    db: Session = Depends(get_db),
):
    company = get_company(
        db=db,
        company_id=company_id,
        user_id=TEMP_USER_ID,
    )

    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return update_company(
        db=db,
        company=company,
        company_data=company_data,
    )


@router.delete(
    "/{company_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_company_api(
    company_id: int,
    db: Session = Depends(get_db),
):
    company = get_company(
        db=db,
        company_id=company_id,
        user_id=TEMP_USER_ID,
    )

    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    delete_company(
        db=db,
        company=company,
    )