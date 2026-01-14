import logging

import uvicorn

from fastapi import FastAPI
from contextlib import asynccontextmanager

from core.config import setting
from core.model import helper_db
from api.routers.chat import router

logging.basicConfig(
    level=setting.log.log_level,
    format=setting.log.log_format,
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler(),
    ],
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        yield
    finally:
        await helper_db.dispose()


app_main = FastAPI()
app_main.include_router(router=router)


@app_main.get("/")
async def get_hello():
    return "Welcome to my app!"


if __name__ == "__main__":
    uvicorn.run(
        "main:app_main",
        host=setting.run.host,
        port=setting.run.port,
    )
