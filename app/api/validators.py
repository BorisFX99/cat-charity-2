from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import charity_project_crud
from app.models import CharityProject


async def check_name_duplicate(
    project_name: str,
    session: AsyncSession,
) -> None:
    """Проверяет, что проекта с таким именем еще нет."""
    project_id = await charity_project_crud.get_project_id_by_name(
        project_name, session
    )
    if project_id is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Проект с таким именем уже существует!',
        )


async def check_charity_project_exists(
    project_id: int,
    session: AsyncSession,
) -> CharityProject:
    """Проверяет, что проект существует, и возвращает его."""
    project = await charity_project_crud.get(project_id, session)
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Целевой проект не найден!',
        )
    return project


async def check_project_before_edit(
    project_id: int,
    session: AsyncSession,
    new_full_amount: int | None = None,
) -> CharityProject:
    """
    Проверки перед редактированием (PATCH):
    1. Существует ли проект.
    2. Не закрыт ли он.
    3. Не пытаемся ли установить сумму меньше уже вложенной.
    """
    project = await check_charity_project_exists(project_id, session)

    if project.fully_invested:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Закрытый проект нельзя редактировать!',
        )

    if (
        new_full_amount is not None
        and new_full_amount < project.invested_amount
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                'Нельзя установить значение full_amount '
                'меньше уже вложенной суммы.'
            ),
        )

    return project


async def check_project_before_delete(
    project_id: int,
    session: AsyncSession,
) -> CharityProject:
    """
    Проверки перед удалением (DELETE):
    1. Существует ли проект.
    2. Нет ли в нем инвестированных средств.
    """
    project = await check_charity_project_exists(project_id, session)

    if project.fully_invested or project.invested_amount > 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='В проект были внесены средства, не подлежит удалению!',
        )

    return project