from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.database import SessionLocal
from core.security import (
    oauth2_scheme,
    get_current_email,
)

from services.user_service import (
    get_user_by_email,
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):

    email = get_current_email(token)

    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

    user = get_user_by_email(
        db,
        email,
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )

    return user