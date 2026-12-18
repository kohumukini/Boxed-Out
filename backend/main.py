from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from core.logger import configure_logging, get_logger
from routes import health

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    configure_logging()
    logger.info("Boxed Out API starting")
    yield
    logger.info("Boxed Out API stopping")


def create_app() -> FastAPI:
    app = FastAPI(title="Boxed Out", lifespan=lifespan)
    app.include_router(health.router)
    return app


app = create_app()
