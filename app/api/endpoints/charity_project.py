from typing import Annotated
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session

from app.schemas import (
    CharityProjectCreate,
    CharityProjectDB,
    CharityProjectUpdate,
)
from app.crud import charity_project_crud
from app.api.validators import (
    check_name_duplicate,
    check_project_before_edit,
    check_project_before_delete,
)
from app.services import invest_funds


router = APIRouter()

SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


@router.post(
    '/',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
    summary='Создать целевой проект',
    description=(
        'Создает новый проект и автоматически распределяет '
        'на него свободные средства из пожертвований.'
    )
)
async def create_new_charity_project(
    project: CharityProjectCreate,
    session: SessionDep,
):
    # Проверяем, что имя проекта уникально
    await check_name_duplicate(project.name, session)

    # 1. Создаем проект, но НЕ коммитим (флаг commit=False)
    new_project = await charity_project_crud.create(
        project, session, commit=False
    )

    # 2. Запускаем инвестирование свободных средств
    await invest_funds(session)

    # 3. Только теперь сохраняем всё разом в БД
    await session.commit()

    # 4. Обновляем объект из БД, чтобы вернуть актуальные данные
    # (ведь invested_amount мог измениться после invest_funds)
    await session.refresh(new_project)

    return new_project


@router.get(
    '/',
    response_model=list[CharityProjectDB],
    response_model_exclude_none=True,
    summary='Показать список всех целевых проектов',
    description='Возвращает список всех проектов либо вернется пустой массив.'
)
async def get_all_charity_projects(
    session: SessionDep,
):
    # Получаем все проекты (если пусто, вернется пустой массив [])
    all_projects = await charity_project_crud.get_multi(session)
    return all_projects


@router.patch(
    '/{project_id}',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
    summary='Редактировать целевой проект',
    description=(
        'Закрытый проект нельзя редактировать; '
        'Нельзя установить требуемую сумму меньше уже вложенной.'
    )
)
async def partially_update_charity_project(
    project_id: int,
    obj_in: CharityProjectUpdate,
    session: SessionDep,
):
    # Валидатор проверит: существует ли, не закрыт ли,
    # и не пытаемся ли установить сумму меньше вложенной
    project = await check_project_before_edit(
        project_id=project_id,
        session=session,
        new_full_amount=obj_in.full_amount,
    )

    # Если меняется имя — проверяем его на уникальность
    if obj_in.name is not None:
        await check_name_duplicate(obj_in.name, session)

    # Обновляем проект
    project = await charity_project_crud.update(project, obj_in, session)
    return project


@router.delete(
    '/{project_id}',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
    summary='Удалить целевой проект',
    description=(
        'Нельзя удалить проект, в который уже были инвестированы средства.'
    )
)
async def remove_charity_project(
    project_id: int,
    session: SessionDep,
):
    # Валидатор проверит: существует ли, и нет ли в нем инвестиций
    project = await check_project_before_delete(project_id, session)

    # Удаляем проект
    project = await charity_project_crud.remove(project, session)
    return project