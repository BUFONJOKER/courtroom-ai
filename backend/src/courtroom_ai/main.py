from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from courtroom_ai.api.v1.router import api_router
from courtroom_ai.core.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.include_router(api_router, prefix=settings.api_prefix)
    return app


app = create_app()
