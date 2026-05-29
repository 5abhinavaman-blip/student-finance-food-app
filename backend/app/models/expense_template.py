from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base


class ExpenseTemplate(Base):

    __tablename__ = "expense_templates"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    category = Column(
        String,
        nullable=False
    )

    default_amount = Column(
        Float,
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    owner = relationship(
        "User",
        backref="templates"
    )