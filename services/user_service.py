from sqlalchemy.orm import Session

from models.user import User


def get_user_by_email(
    db: Session,
    email: str
):
    """
    Get a user by email address.
    """

    return (
        db.query(User)
        .filter(User.email == email)
        .first()
    )


def get_user_by_id(
    db: Session,
    user_id: int
):
    """
    Get a user by ID.
    """

    return (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )