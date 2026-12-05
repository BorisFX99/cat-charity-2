from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import CRUDBase
from app.models import Donation


class CRUDDonation(CRUDBase):

    async def get_all_not_fully_invested(
        self,
        session: AsyncSession,
    ) -> list[Donation]:
        """
        Возвращает все пожертвования, которые еще не полностью
        распределены по проектам, отсортированные по дате (FIFO).
        Пригодится в сервисе инвестирования.
        """
        db_donations = await session.execute(
            select(Donation).where(
                Donation.fully_invested.is_(False)
            ).order_by(Donation.create_date)
        )
        return list(db_donations.scalars().all())


donation_crud = CRUDDonation(Donation)