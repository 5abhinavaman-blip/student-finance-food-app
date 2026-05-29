from pydantic import BaseModel
from datetime import date


class ExpenseCreate(BaseModel):
    category: str
    amount: float
    expense_date: date


class ExpenseResponse(BaseModel):
    id: int
    category: str
    amount: float
    expense_date: date

    class Config:
        from_attributes = True