from sqlalchemy.orm import Session

from app.models.expense_template import ExpenseTemplate


def create_template(
    db: Session,
    category: str,
    amount: float,
    user_id: int
):

    template = ExpenseTemplate(
        category=category,
        default_amount=amount,
        user_id=user_id
    )

    db.add(template)

    db.commit()

    db.refresh(template)

    return template


def get_templates(
    db: Session,
    user_id: int
):

    return db.query(
        ExpenseTemplate
    ).filter(
        ExpenseTemplate.user_id == user_id
    ).all()


def delete_template(
    db: Session,
    template_id: int,
    user_id: int
):

    template = db.query(
        ExpenseTemplate
    ).filter(
        ExpenseTemplate.id == template_id,
        ExpenseTemplate.user_id == user_id
    ).first()

    if not template:
        return False

    db.delete(template)

    db.commit()

    return True