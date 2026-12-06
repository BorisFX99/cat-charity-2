from sqlalchemy import (
    CheckConstraint,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin, InvestmentMixin

from app.constants import (
    PROJECT_NAME_MAX_LENGTH,
    PROJECT_NAME_MIN_LENGTH,
    PROJECT_DESCRIPTION_MIN_LENGTH,
)


class CharityProject(InvestmentMixin, CommonMixin, Base):
    __table_args__ = (
        *InvestmentMixin.__table_args__,
        CheckConstraint(
            f'length(name) >= {PROJECT_NAME_MIN_LENGTH}',
            name='ck_charityproject_name_min'
        ),
        CheckConstraint(
            f'length(description) >= {PROJECT_DESCRIPTION_MIN_LENGTH}',
            name='ck_charityproject_description_min',
        )
    )
    name: Mapped[str] = mapped_column(
        String(PROJECT_NAME_MAX_LENGTH), unique=True, nullable=False
    )
    description: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r})"