from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str


@router.get("/health")
def health() -> HealthResponse:
    """Report that the API process is up. Does not check the database."""
    return HealthResponse(status="ok")
