from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.charity_project import CharityProject


class CRUDCharityProject(CRUDBase):

    async def get_project_id_by_name(
        self,
        project_name: str,
        session: AsyncSession,
    ) -> Optional[int]:
        """Возвращает ID проекта по его имени (для проверки дубликатов)."""
        db_project_id = await session.execute(
            select(CharityProject.id).where(
                CharityProject.name == project_name
            )
        )
        return db_project_id.scalars().first()

    async def get_all_not_fully_invested(
        self,
        session: AsyncSession,
    ) -> list[CharityProject]:
        """
        Возвращает все открытые проекты, отсортированные по дате создания (FIFO).
        Пригодится в сервисе, когда будем распределять новое пожертвование.
        """
        db_projects = await session.execute(
            select(CharityProject).where(
                CharityProject.fully_invested == False
            ).order_by(CharityProject.create_date)
        )
        return list(db_projects.scalars().all())


charity_project_crud = CRUDCharityProject(CharityProject)