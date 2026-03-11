import uuid

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


class ScenarioCreate(BaseModel):
    name: str
    description: str | None = None
    scenario_type: str = "custom"
    parameters: dict | None = None


class ScenarioNaturalLanguage(BaseModel):
    prompt: str


class ScenarioResponse(BaseModel):
    scenario_id: uuid.UUID
    name: str
    status: str
    impact_summary: str | None
    cost_impact: float | None
    ai_recommendation: str | None


@router.get("/")
async def list_scenarios(
    db: AsyncSession = Depends(get_db),
) -> list[ScenarioResponse]:
    """List all scenarios."""
    return []


@router.post("/")
async def create_scenario(
    request: ScenarioCreate,
    db: AsyncSession = Depends(get_db),
) -> ScenarioResponse:
    """Create and run a new scenario."""
    # TODO: Create scenario, run AI analysis
    return ScenarioResponse(
        scenario_id=uuid.uuid4(),
        name=request.name,
        status="draft",
        impact_summary=None,
        cost_impact=None,
        ai_recommendation=None,
    )


@router.post("/natural-language")
async def create_scenario_from_prompt(
    request: ScenarioNaturalLanguage,
    db: AsyncSession = Depends(get_db),
) -> ScenarioResponse:
    """Create a scenario from a plain English description using AI."""
    # TODO: Parse natural language prompt with Azure OpenAI
    # Extract: what changes, which teams, what timeline
    # Run scenario analysis
    return ScenarioResponse(
        scenario_id=uuid.uuid4(),
        name="AI-Generated Scenario",
        status="running",
        impact_summary=None,
        cost_impact=None,
        ai_recommendation=None,
    )


@router.get("/{scenario_id}")
async def get_scenario(
    scenario_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """Get scenario details and results."""
    return {"scenario_id": scenario_id}
