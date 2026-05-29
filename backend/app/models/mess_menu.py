from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date

from app.database import Base


class MessMenu(Base):

    __tablename__ = "mess_menu"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    menu_date = Column(
        Date,
        nullable=False
    )

    meal_type = Column(
        String,
        nullable=False
    )

    food_items = Column(
        String,
        nullable=False
    )