from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base


class MessRating(Base):

    __tablename__ = "mess_ratings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    meal_type = Column(
        String,
        nullable=False
    )

    rating = Column(
        Integer,
        nullable=False
    )

    rating_date = Column(
        Date,
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    owner = relationship(
        "User",
        backref="mess_ratings"
    )