from fastapi import APIRouter, Depends, HTTPException

from app.services.test_service import TestService, get_service
from app.schemas.test import TestCreate, TestRead, TestGet

router = APIRouter()


@router.post("/", response_model=TestRead)
async def register_test(test_in: TestCreate, service: TestService = Depends(get_service)):
    try:
        return await service.register_test(test_in)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{id}", response_model=TestRead)
async def register_test(id: int, service: TestService = Depends(get_service)):
    try:
        return await service.get_test(TestGet(id=id))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
