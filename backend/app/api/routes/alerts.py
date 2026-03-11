import uuid

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


class AlertResponse(BaseModel):
    alert_id: uuid.UUID
    title: str
    description: str | None
    severity: str
    category: str
    team_name: str | None
    ai_classification: str | None
    status: str
    created_at: str


@router.get("/")
async def list_alerts(
    severity: str | None = None,
    status: str | None = None,
    db: AsyncSession = Depends(get_db),
) -> list[AlertResponse]:
    """List alerts, optionally filtered by severity or status."""
    return []


@router.post("/{alert_id}/acknowledge")
async def acknowledge_alert(
    alert_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """Acknowledge an alert."""
    return {"alert_id": alert_id, "status": "acknowledged"}


@router.post("/{alert_id}/resolve")
async def resolve_alert(
    alert_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """Resolve an alert."""
    return {"alert_id": alert_id, "status": "resolved"}


@router.get("/summary")
async def get_alert_summary(
    db: AsyncSession = Depends(get_db),
):
    """Get alert counts by severity."""
    return {"critical": 0, "warning": 0, "info": 0}
