from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from app.core.config import settings

router = APIRouter()

AZURE_AUTHORIZE_URL = f"{settings.azure_authority_url}/oauth2/v2.0/authorize"
AZURE_TOKEN_URL = f"{settings.azure_authority_url}/oauth2/v2.0/token"


@router.get("/login")
async def login():
    """Redirect to Azure AD login."""
    params = {
        "client_id": settings.azure_client_id,
        "response_type": "code",
        "redirect_uri": f"{settings.cors_origins[0]}/api/v1/auth/callback",
        "scope": "openid profile email",
        "response_mode": "query",
    }
    query = "&".join(f"{k}={v}" for k, v in params.items())
    return RedirectResponse(url=f"{AZURE_AUTHORIZE_URL}?{query}")


@router.get("/callback")
async def callback(code: str):
    """Handle OAuth callback from Azure AD."""
    # Exchange code for token using authlib
    # Create/update user in database
    # Set session cookie
    return {"message": "Authentication callback - implement with authlib"}


@router.get("/me")
async def get_current_user():
    """Get the current authenticated user."""
    # Read from session/JWT
    return {"message": "Get current user - implement with session middleware"}


@router.post("/logout")
async def logout():
    """Clear session and redirect to Azure AD logout."""
    return {"message": "Logged out"}
