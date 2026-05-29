from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database import Base


class Restaurant(Base):

    __tablename__ = "restaurants"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String,
        nullable=False
    )

    cuisine = Column(
        String,
        nullable=False
    )

    avg_cost = Column(
        Float,
        nullable=False
    )

    distance = Column(
        Float,
        nullable=False
    )

    category = Column(
        String,
        nullable=False
    )

    image_url = Column(
        String,
        nullable=True
    )