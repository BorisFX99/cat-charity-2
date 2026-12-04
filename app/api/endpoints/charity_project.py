from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.crud.charity_project import charity_project_crud
from app.api.validators import (
    check_name_duplicate,
    check_charity_project_exists,
    check_project_before_edit,
    check_project_before_delete,
)
from app.schemas.charity_project import (
    CharityProjectCreate,
    CharityProjectDB,
    CharityProjectUpdate,
)
# Импорт сервиса инвестирования (пока закомментирован, так как файла еще нет)
# from app.services.investing import invest_in_new_project

router = APIRouter()

SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


@router.post(
    '/',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
)
async def create_new_charity_project(
    project: CharityProjectCreate,
    session: SessionDep,
):
    # Проверяем, что имя проекта уникально 
    await check_name_duplicate(project.name, session)

    # Создаем проект
    new_project = await charity_project_crud.create(project, session)

    # TODO: Здесь должен быть вызов сервиса инвестирования свободных средств
    # new_project = await invest_in_new_project(new_project, session)

    return new_project


@router.get(
    '/',
    response_model=list[CharityProjectDB],
    response_model_exclude_none=True,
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