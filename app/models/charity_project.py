from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin, InvestmentMixin


class CharityProject(InvestmentMixin, CommonMixin, Base):
    __table_args__ = (
        CheckConstraint('length(name) >= 5', name='ck_charityproject_name_min'),
        CheckConstraint(
            'length(description) >= 10',
            name='ck_charityproject_description_min',
        ),
        CheckConstraint(
            'full_amount > 0',
            name='ck_charityproject_full_amount_pos',
        ),
    )

    name: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )
    description: Mapped[str] = mapped_column(
        Text, nullable=False
    )