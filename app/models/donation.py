from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Integer,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin, InvestmentMixin


class Donation(InvestmentMixin, CommonMixin, Base):
    __table_args__ = (
        CheckConstraint(
            'full_amount > 0',
            name='ck_donation_full_amount_pos',
        ),
        CheckConstraint(
            'invested_amount >= 0',
            name='ck_donation_invested_amount_non_neg',
        ),
    )

    comment: Mapped[str | None] = mapped_column(
        Text, nullable=True, default=None
    )
