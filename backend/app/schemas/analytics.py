from pydantic import BaseModel


class DashboardSummary(BaseModel):

    total_expenses: float

    monthly_expenses: float

    weekly_expenses: float

    remaining_budget: float


class CategorySummary(BaseModel):

    category: str

    total: float