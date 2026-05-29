from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies.db import get_db

from app.dependencies.auth import get_current_user

from app.models.user import User

from app.services.analytics_service import (
    get_dashboard_summary,
    category_breakdown,
    monthly_trend
)

router = APIRouter()
@router.get("/dashboard")
def dashboard_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_dashboard_summary(
        db,
        current_user
    )
@router.get("/categories")
def categories(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return category_breakdown(
        db,
        current_user.id
    )
@router.get("/monthly")
def monthly(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return monthly_trend(
        db,
        current_user.id
    )