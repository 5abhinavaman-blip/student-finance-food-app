from sqlalchemy.orm import Session

from sqlalchemy import func

from datetime import date

from app.models.mess_menu import MessMenu
from app.models.mess_rating import MessRating
def create_menu(
    db: Session,
    menu
):

    new_menu = MessMenu(
        menu_date=menu.menu_date,
        meal_type=menu.meal_type,
        food_items=menu.food_items
    )

    db.add(new_menu)

    db.commit()

    db.refresh(new_menu)

    return new_menu

def get_today_menu(
    db: Session
):

    today = date.today()

    return db.query(
        MessMenu
    ).filter(
        MessMenu.menu_date == today
    ).all()

def rate_meal(
    db: Session,
    rating,
    user_id: int
):

    new_rating = MessRating(
        meal_type=rating.meal_type,
        rating=rating.rating,
        rating_date=rating.rating_date,
        user_id=user_id
    )

    db.add(new_rating)

    db.commit()

    db.refresh(new_rating)

    return new_rating

def get_rating_analytics(
    db: Session
):

    result = db.query(
        MessRating.meal_type,
        func.avg(MessRating.rating)
    ).group_by(
        MessRating.meal_type
    ).all()

    return [
        {
            "meal_type": row[0],
            "average_rating": round(
                float(row[1]),
                2
            )
        }
        for row in result
    ]
