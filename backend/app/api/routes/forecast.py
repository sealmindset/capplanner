import uuid

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


class ForecastRequest(BaseModel):
    team_id: uuid.UUID | None = None
    horizon_days: int = 90
    include_ai_recommendations: bool = True


class ForecastGap(BaseModel):
    team_name: str
    period: str
    gap_hours: float
    risk_level: str
    ai_recommendation: str | None


class ForecastResponse(BaseModel):
    forecast_id: uuid.UUID
    confidence_score: float
    gaps: list[ForecastGap]
    summary: str


@router.post("/run")
async def run_forecast(
    request: ForecastRequest,
    db: AsyncSession = Depends(get_db),
) -> ForecastResponse:
    """Run an AI-powered demand forecast."""
    # TODO: Call AI forecasting service
    # 1. Pull historical data from Jira (velocity), Tempo (hours), capacity snapshots
    # 2. Feed to ML model for demand prediction
    # 3. Compare predicted demand vs available supply
    # 4. Generate recommendations via Azure OpenAI
    return ForecastResponse(
        forecast_id=uuid.uuid4(),
        confidence_score=0.0,
        gaps=[],
        summary="Forecast not yet implemented",
    )


@router.get("/history")
async def get_forecast_history(
    db: AsyncSession = Depends(get_db),
):
    """Get past forecast runs and their accuracy."""
    # TODO: Query forecast_runs with results
    return []


@router.get("/{forecast_id}")
async def get_forecast_detail(
    forecast_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """Get details of a specific forecast run."""
    # TODO: Query forecast run with results
    return {"forecast_id": forecast_id}
