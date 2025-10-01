from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
from fastapi import Depends

from app.models.test import Test
from app.schemas.test import TestCreate
from app.db.session import get_session



class TestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_test(self, test: str) -> Optional[Test]:
        result = await self.session.execute(select(Test).where(Test.test == test))
        return result.scalar_one_or_none()

    async def get_by_id(self, id: int) -> Optional[Test]:
        result = await self.session.execute(select(Test).where(Test.id == id))
        return result.scalar_one_or_none()

    async def create(self, test_in: TestCreate) -> Test:
        user = Test(test=test_in.test)
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

def get_repo(session: AsyncSession = Depends(get_session)) -> TestRepository:
    return TestRepository(session)