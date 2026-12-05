from fastapi import APIRouter

# импортируем роутеры из пакета app.api.endpoints:
from .endpoints import charity_project_router, donation_router

# Создаём главный роутер:
main_router = APIRouter()
# Подключаем роутеры из модулей к главному роутеру:
main_router.include_router(
    charity_project_router,
    prefix='/charity_project',
    tags=['charity_projects']
)
main_router.include_router(
    donation_router,
    prefix='/donation',
    tags=['donations']
)
