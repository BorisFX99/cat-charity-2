from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    PositiveInt,
    field_validator,
)


# Базовый класс схемы
class CharityProjectBase(BaseModel):
    name: Optional[str] = Field(
        None,
        min_length=5,
        max_length=100
    )
    description: Optional[str] = Field(
        None,
        min_length=10
    )


# Схема для создания (POST)
class CharityProjectCreate(CharityProjectBase):
    # Переопределяем поля, делая их обязательными
    name: str = Field(
        ...,
        min_length=5,
        max_length=100
    )
    description: str = Field(
        ...,
        min_length=10
    )
    # PositiveInt гарантирует, что число будет > 0 (как в задании)
    full_amount: PositiveInt

    model_config = ConfigDict(
        str_strip_whitespace=True,
        # Запрещает лишние поля, в Swagger "Additional properties forbidden"
        extra='forbid'
    )


# Схема для ответа (GET, POST и т.д.)
class CharityProjectDB(CharityProjectCreate):
    id: int
    invested_amount: int
    fully_invested: bool
    create_date: datetime
    close_date: Optional[datetime] = None

    # from_attributes нужен, чтобы FastAPI мог читать данные из ORM-модели
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra='forbid'
    )


# Схема для обновления (PATCH)
class CharityProjectUpdate(CharityProjectBase):
    # В Swagger у полей указано (string | null), поэтому все поля опциональны
    # и по умолчанию None.
    # Значения ограничений (min_length, max_length, >0) сохраняются.
    full_amount: Optional[PositiveInt] = None

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra='forbid'
    )

    @field_validator("name")
    @classmethod
    def name_must_not_be_null(cls, value: str | None) -> str | None:
        # Запрещаем явную передачу null, разрешаем только отсутствие поля
        if value is None:
            raise ValueError("Поле name не может быть null")
        return value

    @field_validator("full_amount")
    @classmethod
    def full_amount_must_not_be_null(cls, value: int | None) -> int | None:
        if value is None:
            raise ValueError("Поле full_amount не может быть null")
        return value