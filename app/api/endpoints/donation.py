from typing import Annotated
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.crud import donation_crud
from app.schemas import (
    DonationCreate,
    DonationDB,
    DonationFullInfoDB,
)
from app.services import invest_funds

router = APIRouter()

SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


@router.post(
    '/',
    response_model=DonationFullInfoDB,  # <-- Возвращаем полную схему
    response_model_exclude_none=True,
    summary='Создать пожертвование',
    description='Создает новое пожертвование котику.'
)
async def create_new_donation(
    donation: DonationCreate,
    session: SessionDep,
):
    # Создаем пожертвование, но НЕ коммитим (флаг commit=False)
    new_donation = await donation_crud.create(
        donation, session, commit=False
    )

    # Запускаем инвестирование
    # (сервис найдет открытые проекты и распределит деньги)
    await invest_funds(session)

    # Только теперь сохраняем всё разом в БД (единая транзакция)
    await session.commit()

    # Обновляем объект из БД, чтобы вернуть актуальные данные
    # (так как invested_amount мог измениться после invest_funds)
    await session.refresh(new_donation)

    return new_donation


@router.get(
    '/',
    response_model=list[DonationDB],  # <-- Для списка возвращаем базовую схему
    response_model_exclude_none=True,
    summary='Показать все пожертвования',
    description='Показать список всех пожертвований.'
)
async def get_all_donations(
    session: SessionDep,
):
    # Получаем все пожертвования (если пусто, вернется пустой массив [])
    all_donations = await donation_crud.get_multi(session)
    return all_donations