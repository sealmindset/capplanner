import uuid

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


class ReportRequest(BaseModel):
    report_type: str  # capacity, financial, forecast, executive
    prompt: str | None = None  # For AI-generated reports


class ReportResponse(BaseModel):
    report_id: uuid.UUID
    name: str
    report_type: str
    generated_by: str
    ai_generated: bool
    content: str | None
    created_at: str


@router.get("/")
async def list_reports(
    report_type: str | None = None,
    db: AsyncSession = Depends(get_db),
) -> list[ReportResponse]:
    """List all generated reports."""
    return []


@router.post("/generate")
async def generate_report(
    request: ReportRequest,
    db: AsyncSession = Depends(get_db),
) -> ReportResponse:
    """Generate a report. If prompt is provided, uses AI to create a custom report."""
    # TODO: If prompt provided, use Azure OpenAI to generate custom report
    # Otherwise, generate standard report template
    return ReportResponse(
        report_id=uuid.uuid4(),
        name=f"{request.report_type.title()} Report",
        report_type=request.report_type,
        generated_by="AI",
        ai_generated=True,
        content=None,
        created_at="",
    )


@router.get("/{report_id}")
async def get_report(
    report_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """Get a specific report."""
    return {"report_id": report_id}


@router.get("/{report_id}/export")
async def export_report(
    report_id: uuid.UUID,
    format: str = "pdf",
    db: AsyncSession = Depends(get_db),
):
    """Export report as PDF or CSV."""
    return {"report_id": report_id, "format": format}
