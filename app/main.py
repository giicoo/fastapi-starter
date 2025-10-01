from fastapi import FastAPI
from app.api.v1 import test

app = FastAPI(title="FastAPI Layered Template")

app.include_router(test.router, prefix="/users", tags=["users"])
