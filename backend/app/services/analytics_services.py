from sqlalchemy.orm import Session

from sqlalchemy import func

from datetime import date
from datetime import timedelta

from app.models.expense import Expense
from app.models.user import User


def get_dashboard_summary(
    db: Session,
    user: User
):

    today = date.today()

    week_start = today - timedelta(days=7)

    month_start = today.replace(day=1)

    total_expenses = db.query(
        func.coalesce(
            func.sum(Expense.amount),
            0
        )
    ).filter(
        Expense.user_id == user.id
    ).scalar()

    weekly_expenses = db.query(
        func.coalesce(
            func.sum(Expense.amount),
            0
        )
    ).filter(
        Expense.user_id == user.id,
        Expense.expense_date >= week_start
    ).scalar()

    monthly_expenses = db.query(
        func.coalesce(
            func.sum(Expense.amount),
            0
        )
    ).filter(
        Expense.user_id == user.id,
        Expense.expense_date >= month_start
    ).scalar()

    remaining_budget = (
        user.monthly_budget -
        monthly_expenses
    )

    return {
        "total_expenses": total_expenses,
        "weekly_expenses": weekly_expenses,
        "monthly_expenses": monthly_expenses,
        "remaining_budget": remaining_budget
    }
    from sqlalchemy import desc


def category_breakdown(
    db: Session,
    user_id: int
):

    result = db.query(
        Expense.category,
        func.sum(Expense.amount)
    ).filter(
        Expense.user_id == user_id
    ).group_by(
        Expense.category
    ).order_by(
        desc(
            func.sum(
                Expense.amount
            )
        )
    ).all()

    return [
        {
            "category": row[0],
            "total": row[1]
        }
        for row in result
    ]
def monthly_trend(
    db: Session,
    user_id: int
):

    expenses = db.query(
        Expense
    ).filter(
        Expense.user_id == user_id
    ).all()

    monthly = {}

    for expense in expenses:

        key = expense.expense_date.strftime(
            "%Y-%m"
        )

        monthly[key] = monthly.get(
            key,
            0
        ) + expense.amount

    return monthly