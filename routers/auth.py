from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.dependencies import get_db
from schemas.user import (
    UserRegister,
    UserLogin,
    UserResponse,
    Token
)
from services.auth_service import (
    register_user,
    login_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ----------------------------------------
# Register User
# ----------------------------------------
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user"
)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    try:
        return register_user(db, user)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


# ----------------------------------------
# Login User
# ----------------------------------------
@router.post(
    "/login",
    response_model=Token,
    summary="Login User"
)
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    return login_user(
        db=db,
        email=user.email,
        password=user.password
    )