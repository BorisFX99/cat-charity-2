from fastapi import APIRouter

# импортируем роутеры из пакета app.api.endpoints:
from app.api.endpoints import meeting_room_router, reservation_router

# Создаём главный роутер:
main_router = APIRouter()
# Подключаем роутеры из модулей к главному роутеру:
main_router.include_router(
    meeting_room_router,
    prefix='/meeting_rooms',
    tags=['Meeting Rooms']
)
main_router.include_router(
    reservation_router,
    prefix='/reservations',
    tags=['Reservations']
)
