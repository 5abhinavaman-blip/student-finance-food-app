from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies.db import get_db

from app.dependencies.auth import (
    get_current_user
)

from app.models.user import User

from app.services.recommendation_service import (
    get_all_restaurants,
    get_budget_restaurants,
    get_food_combos,
    get_smart_recommendations
)

router = APIRouter()
@router.get("/restaurants")
def restaurants(
    db: Session = Depends(get_db)
):

    return get_all_restaurants(
        db
    )
@router.get("/budget/{amount}")
def budget_restaurants(
    amount: float,
    db: Session = Depends(get_db)
):

    return get_budget_restaurants(
        db,
        amount
    )
@router.get("/combos")
def combos(
    db: Session = Depends(get_db)
):

    return get_food_combos(
        db
    )
@router.get("/smart")
def smart_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return get_smart_recommendations(
        db,
        current_user
    )