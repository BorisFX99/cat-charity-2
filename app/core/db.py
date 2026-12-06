from datetime import datetime
from sqlalchemy import Integer, Boolean, DateTime, CheckConstraint
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    declared_attr
)

from app.core.config import settings


class Base(DeclarativeBase):
    pass


# Общий абстрактный класс для всех моделей
class CommonMixin:

    __abstract__ = True

    @declared_attr
    def __tablename__(cls):
        # Имя таблицы будет создано из названия модели в нижнем регистре.
        return cls.__name__.lower()

    # Во все таблицы будет добавлено поле ID.
    id: Mapped[int] = mapped_column(Integer, primary_key=True)


# Абстрактный класс только для моделей инвестирования
class InvestmentMixin:
    __abstract__ = True

    __table_args__ = (
        CheckConstraint(
            'full_amount > 0',
            name='ck_full_amount_positive',
        ),
    )
    full_amount: Mapped[int] = mapped_column(Integer, nullable=False)
    invested_amount: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )
    fully_invested: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    # Передаётся функция
    create_date: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow
    )
    close_date: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True, default=None
    )


# Создаем движок
engine = create_async_engine(settings.database_url)

AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


# Асинхронный генератор сессий.
async def get_async_session():
    async with AsyncSessionLocal() as async_session:
        yield async_session
