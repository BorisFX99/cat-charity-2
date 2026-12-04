from fastapi import FastAPI

# Импортируем настройки проекта из config.py.
from app.core.config import settings

# Импортируем главный роутер.
from app.api.routers import main_router


app = FastAPI(
  title=settings.app_title,
  description=settings.app_description
)

# Подключаем роутер.
app.include_router(main_router)
