from sqlalchemy.orm import Session

from app.models.user import User

from app.schemas.user import UserRegister
from app.schemas.user import UserLogin

from app.utils.hashing import hash_password
from app.utils.hashing import verify_password

from app.utils.jwt_handler import create_access_token


def register_user(
    db: Session,
    user: UserRegister
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        return None

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        monthly_budget=user.monthly_budget
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user


def login_user(
    db: Session,
    user: UserLogin
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        return None

    if not verify_password(
        user.password,
        existing_user.password
    ):
        return None

    token = create_access_token(
        {"sub": str(existing_user.id)}
    )

    return token