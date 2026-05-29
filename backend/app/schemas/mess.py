from pydantic import BaseModel

from datetime import date


class MenuCreate(BaseModel):

    menu_date: date

    meal_type: str

    food_items: str


class RatingCreate(BaseModel):

    meal_type: str

    rating: int

    rating_date: date