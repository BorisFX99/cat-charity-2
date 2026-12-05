from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import charity_project_crud, donation_crud


async def invest_funds(session: AsyncSession) -> None:
    """
    Универсальный сервис инвестирования.
    Работает в две стороны:
    1. Если есть свободные деньги в донатах —
    распределяет их по открытым проектам.
    2. Если есть новые проекты без денег — берет деньги из свободных донатов.
    """

    # Шаг 1: Получаем все открытые проекты и все свободные донаты.
    # Оба списка отсортированы по дате создания (FIFO) берем из CRUD-методов.
    projects = await charity_project_crud.get_all_not_fully_invested(session)
    donations = await donation_crud.get_all_not_fully_invested(session)

    # Если нет проектов или нет денег — инвестировать нечего
    if not projects or not donations:
        return

    # Индексы для прохода по спискам
    project_idx = 0
    donation_idx = 0

    # Шаг 2: Запускаем цикл, пока не закончатся проекты или пожертвования
    while project_idx < len(projects) and donation_idx < len(donations):
        project = projects[project_idx]
        donation = donations[donation_idx]

        # Сколько не хватает проекту (свободный остаток цели)
        project_remains = project.full_amount - project.invested_amount
        # Сколько свободных денег в пожертвовании
        donation_remains = donation.full_amount - donation.invested_amount

        # Находим минимальную сумму для перевода
        # Либо минимальную от доната либо минимальную для покрытия проекта
        transfer_amount = min(project_remains, donation_remains)

        # Переводим деньги
        project.invested_amount += transfer_amount
        donation.invested_amount += transfer_amount

        # Шаг 3: Проверяем, закрылся ли проект
        if project.invested_amount == project.full_amount:
            project.fully_invested = True
            project.close_date = datetime.utcnow()
            project_idx += 1  # Переходим к следующему проекту

        # Шаг 4: Проверяем, закрылось ли пожертвование
        if donation.invested_amount == donation.full_amount:
            donation.fully_invested = True
            # donation.close_date = datetime.now()
            donation.close_date = datetime.utcnow()
            donation_idx += 1  # Переходим к следующему пожертвованию

    #  Все изменения (и в проектах, и в донатах)
    #  сохранятся в рамках одной транзакции. Не здесь!
