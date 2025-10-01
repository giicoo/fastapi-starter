from fastapi import Depends

from app.repositories.test_repo import TestRepository, get_repo
from app.schemas.test import TestCreate, TestRead, TestGet


class TestService:
    def __init__(self, repo: TestRepository):
        self.repo = repo

    async def register_test(self, test_in: TestCreate) -> TestRead:
        existing = await self.repo.get_by_test(test_in.test)
        if existing:
            raise ValueError("User already exists")

        test = await self.repo.create(test_in)
        return TestRead.model_validate(test)

    async def get_test(self, test_in: TestGet):
        existing = await self.repo.get_by_id(test_in.id)
        if not existing:
            raise ValueError("Not exists")

        return TestRead.model_validate(existing)

def get_service(repo: TestRepository = Depends(get_repo)) -> TestService:
    return TestService(repo)