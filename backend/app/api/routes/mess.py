from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies.db import get_db

from app.dependencies.auth import get_current_user

from app.models.user import User

from app.schemas.mess import (
    MenuCreate,
    RatingCreate
)

from app.services.mess_service import (
    create_menu,
    get_today_menu,
    rate_meal,
    get_rating_analytics
)

router = APIRouter()
@router.post("/menu")
def add_menu(
    menu: MenuCreate,
    db: Session = Depends(get_db)
):

    return create_menu(
        db,
        menu
    )
@router.get("/menu")
def today_menu(
    db: Session = Depends(get_db)
):

    return get_today_menu(
        db
    )
@router.post("/rating")
def submit_rating(
    rating: RatingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return rate_meal(
        db,
        rating,
        current_user.id
    )
@router.get("/analytics")
def analytics(
    db: Session = Depends(get_db)
):

    return get_rating_analytics(
        db
    )