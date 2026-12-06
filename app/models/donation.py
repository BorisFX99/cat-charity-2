from sqlalchemy import (
    CheckConstraint,
    Text
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin, InvestmentMixin


class Donation(InvestmentMixin, CommonMixin, Base):
    __table_args__ = (
        *InvestmentMixin.__table_args__,
        CheckConstraint(
            'invested_amount >= 0',
            name='ck_donation_invested_amount_non_neg',
        )
    )

    comment: Mapped[str | None] = mapped_column(
        Text, nullable=True, default=None
    )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"id={self.id}, "
            f"full_amount={self.full_amount}, "
            f"invested_amount={self.invested_amount}"
            f")"
        )
