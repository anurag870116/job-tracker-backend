from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.dependencies import (
    get_db,
    get_current_user,
)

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
    tags=["Companies"],
)


@router.post(
    "",
    response_model=CompanyResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_company_api(
    company: CompanyCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
        )

    return create_company(
        db=db,
        company=company,
        user_id=current_user.id,
    )


@router.get(
    "",
    response_model=list[CompanyResponse],
)
def get_companies_api(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
        )

    return get_companies(
        db=db,
        user_id=current_user.id,
    )


@router.get(
    "/{company_id}",
    response_model=CompanyResponse,
)
def get_company_api(
    company_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
        )

    company = get_company(
        db=db,
        company_id=company_id,
        user_id=current_user.id,
    )

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found",
        )

    return company


@router.put(
    "/{company_id}",
    response_model=CompanyResponse,
)
def update_company_api(
    company_id: int,
    company: CompanyUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
        )

    updated_company = update_company(
        db=db,
        company_id=company_id,
        company=company,
        user_id=current_user.id,
    )

    if updated_company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found",
        )

    return updated_company


@router.delete(
    "/{company_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_company_api(
    company_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
        )

    deleted = delete_company(
        db=db,
        company_id=company_id,
        user_id=current_user.id,
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found",
        )

    return None