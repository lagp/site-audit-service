"""ASGI entry point: `uvicorn site_audit.main:app`."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from site_audit.api import health
from site_audit.config import get_settings


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    # Load settings on startup so a bad configuration stops the API immediately.
    get_settings()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title="site-audit-service",
        summary="Runs PageSpeed Insights audits, stores history and compares results.",
        version="0.1.0",
        lifespan=lifespan,
    )
    app.include_router(health.router)
    return app


app = create_app()
