from sqlalchemy.orm import Session

from app.models.expense import Expense

from app.schemas.expense import ExpenseCreate


def create_expense(
    db: Session,
    expense: ExpenseCreate,
    user_id: int
):

    new_expense = Expense(
        category=expense.category,
        amount=expense.amount,
        expense_date=expense.expense_date,
        user_id=user_id
    )

    db.add(new_expense)

    db.commit()

    db.refresh(new_expense)

    return new_expense


def get_user_expenses(
    db: Session,
    user_id: int
):

    return db.query(Expense).filter(
        Expense.user_id == user_id
    ).all()


def delete_expense(
    db: Session,
    expense_id: int,
    user_id: int
):

    expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == user_id
    ).first()

    if not expense:
        return False

    db.delete(expense)

    db.commit()

    return True