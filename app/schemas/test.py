from pydantic import BaseModel

class TestGet(BaseModel):
    id: int

class TestCreate(BaseModel):
    test: str


class TestRead(BaseModel):
    id: int
    test: str

    model_config = {"from_attributes": True}
