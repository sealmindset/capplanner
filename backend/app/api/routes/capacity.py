import uuid
from datetime import date

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


class TeamCapacityResponse(BaseModel):
    team_id: uuid.UUID
    team_name: str
    total_headcount: int
    available_hours: float
    allocated_hours: float
    logged_hours: float
    utilization_percent: float
    status: str


class MemberCapacityResponse(BaseModel):
    member_id: uuid.UUID
    name: str
    role_title: str
    allocation_percent: int
    projects: list[str]
    hours_logged: float
    hours_available: float


@router.get("/teams")
async def get_team_capacities(
    sprint: str | None = None,
    db: AsyncSession = Depends(get_db),
) -> list[TeamCapacityResponse]:
    """Get capacity overview for all teams."""
    # TODO: Query teams with latest capacity snapshots
    return []


@router.get("/teams/{team_id}")
async def get_team_capacity(
    team_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
) -> TeamCapacityResponse:
    """Get capacity details for a specific team."""
    # TODO: Query team with members and allocations
    return TeamCapacityResponse(
        team_id=team_id, team_name="", total_headcount=0,
        available_hours=0, allocated_hours=0, logged_hours=0,
        utilization_percent=0, status="unknown",
    )


@router.get("/teams/{team_id}/members")
async def get_team_members(
    team_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
) -> list[MemberCapacityResponse]:
    """Get individual member capacity for a team."""
    # TODO: Query team members with their allocations
    return []


@router.get("/snapshot")
async def get_capacity_snapshot(
    start_date: date = Query(...),
    end_date: date = Query(...),
    team_id: uuid.UUID | None = None,
    db: AsyncSession = Depends(get_db),
):
    """Get historical capacity data for charts."""
    # TODO: Query capacity snapshots for the date range
    return []
