from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    PositiveInt
)


# Базовый класс схемы
class DonationBase(BaseModel):
    full_amount: PositiveInt
    comment: Optional[str] = Field(
        None,
        min_length=1
    )


# Схема для создания (POST)
class DonationCreate(DonationBase):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra='forbid'
    )


# Схема для ответа в обычном списке (GET) и при создании (POST)
class DonationDB(DonationBase):
    id: int
    create_date: datetime

    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra='forbid'
    )


# Схема с полной информацией (для админа/внутренних нужд)
class DonationFullInfoDB(DonationDB):
    invested_amount: int
    fully_invested: bool
    close_date: Optional[datetime] = None

    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra='forbid'
    )