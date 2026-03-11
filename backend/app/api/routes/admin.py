import uuid

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


# --- User Management ---
class UserUpdate(BaseModel):
    role: str | None = None
    is_active: bool | None = None


@router.get("/users")
async def list_users(db: AsyncSession = Depends(get_db)):
    """List all users."""
    return []


@router.put("/users/{user_id}")
async def update_user(user_id: uuid.UUID, update: UserUpdate, db: AsyncSession = Depends(get_db)):
    """Update user role or status."""
    return {"user_id": user_id, "updated": True}


# --- Integration Management ---
class IntegrationStatus(BaseModel):
    name: str
    status: str
    last_sync: str | None
    record_count: int


@router.get("/integrations")
async def get_integration_status(db: AsyncSession = Depends(get_db)) -> list[IntegrationStatus]:
    """Get status of all integrations."""
    return [
        IntegrationStatus(name="Jira", status="disconnected", last_sync=None, record_count=0),
        IntegrationStatus(name="Oracle EBS", status="disconnected", last_sync=None, record_count=0),
        IntegrationStatus(name="Tempo", status="disconnected", last_sync=None, record_count=0),
        IntegrationStatus(name="Entra ID", status="disconnected", last_sync=None, record_count=0),
    ]


@router.post("/integrations/{integration}/sync")
async def trigger_sync(integration: str, db: AsyncSession = Depends(get_db)):
    """Trigger a manual sync for an integration."""
    return {"integration": integration, "status": "sync_started"}


# --- AI Prompt Management (Tier 3) ---
class PromptUpdate(BaseModel):
    content: str
    system_message: str | None = None
    parameters: dict | None = None
    change_summary: str


@router.get("/prompts")
async def list_prompts(db: AsyncSession = Depends(get_db)):
    """List all managed AI prompts."""
    return []


@router.get("/prompts/{slug}")
async def get_prompt(slug: str, db: AsyncSession = Depends(get_db)):
    """Get a prompt by slug with version history."""
    return {"slug": slug}


@router.put("/prompts/{slug}")
async def update_prompt(slug: str, update: PromptUpdate, db: AsyncSession = Depends(get_db)):
    """Update a prompt (creates new version)."""
    return {"slug": slug, "updated": True}


@router.post("/prompts/{slug}/test")
async def test_prompt(slug: str, input_data: dict, db: AsyncSession = Depends(get_db)):
    """Test a prompt with sample input."""
    return {"slug": slug, "result": "Test not yet implemented"}


@router.post("/prompts/{slug}/restore")
async def restore_prompt_version(slug: str, version: int, db: AsyncSession = Depends(get_db)):
    """Rollback a prompt to a previous version."""
    return {"slug": slug, "restored_version": version}


@router.get("/prompts/{slug}/audit")
async def get_prompt_audit_log(slug: str, db: AsyncSession = Depends(get_db)):
    """View change log for a prompt."""
    return []


# --- Audit Log ---
@router.get("/audit-log")
async def get_audit_log(db: AsyncSession = Depends(get_db)):
    """Get system audit log."""
    return []
