"""Health check endpoint, used by Docker and load balancers."""

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: Literal["ok"]


@router.get("/health")
async def health() -> HealthResponse:
    """Report that the API is up. The database check is added with the data layer."""
    return HealthResponse(status="ok")
