from sqlalchemy.orm import Session

from app.models.restaurant import Restaurant

from app.models.user import User

from app.models.expense import Expense

from sqlalchemy import func

from datetime import date
def get_all_restaurants(
    db: Session
):

    return db.query(
        Restaurant
    ).all()
def get_budget_restaurants(
    db: Session,
    budget_limit: float
):

    return db.query(
        Restaurant
    ).filter(
        Restaurant.avg_cost <= budget_limit
    ).all()
def get_food_combos(
    db: Session
):

    return db.query(
        Restaurant
    ).filter(
        Restaurant.avg_cost <= 150
    ).all()
def get_smart_recommendations(
    db: Session,
    user: User
):

    month_start = date.today().replace(
        day=1
    )

    monthly_spend = db.query(
        func.coalesce(
            func.sum(
                Expense.amount
            ),
            0
        )
    ).filter(
        Expense.user_id == user.id,
        Expense.expense_date >= month_start
    ).scalar()

    remaining_budget = (
        user.monthly_budget -
        monthly_spend
    )

    if remaining_budget > 3000:

        return db.query(
            Restaurant
        ).filter(
            Restaurant.avg_cost <= 300
        ).all()

    elif remaining_budget > 1000:

        return db.query(
            Restaurant
        ).filter(
            Restaurant.avg_cost <= 150
        ).all()

    else:

        return db.query(
            Restaurant
        ).filter(
            Restaurant.avg_cost <= 80
        ).all()