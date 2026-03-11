import httpx
from app.core.config import settings


class EntraIDClient:
    """Client for Microsoft Graph API (Entra ID) - pulls people, roles, and org structure."""

    GRAPH_URL = "https://graph.microsoft.com/v1.0"

    def __init__(self):
        self.tenant_id = settings.azure_tenant_id
        self.client_id = settings.azure_client_id
        self.client_secret = settings.azure_client_secret
        self._token: str | None = None

    async def _get_token(self) -> str:
        """Get an app-only access token via client credentials flow."""
        if self._token:
            return self._token

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"https://login.microsoftonline.com/{self.tenant_id}/oauth2/v2.0/token",
                data={
                    "grant_type": "client_credentials",
                    "client_id": self.client_id,
                    "client_secret": self.client_secret,
                    "scope": "https://graph.microsoft.com/.default",
                },
            )
            response.raise_for_status()
            self._token = response.json()["access_token"]
            return self._token

    async def _request(self, method: str, path: str, **kwargs) -> dict:
        token = await self._get_token()
        async with httpx.AsyncClient() as client:
            response = await client.request(
                method,
                f"{self.GRAPH_URL}{path}",
                headers={"Authorization": f"Bearer {token}"},
                **kwargs,
            )
            response.raise_for_status()
            return response.json()

    async def get_users(self, department: str | None = None) -> list[dict]:
        """Get users from Entra ID, optionally filtered by department."""
        select = "id,displayName,mail,jobTitle,department,employeeId"
        filter_str = f"department eq '{department}'" if department else None
        params = {"$select": select, "$top": "999"}
        if filter_str:
            params["$filter"] = filter_str
        data = await self._request("GET", "/users", params=params)
        return data.get("value", [])

    async def get_user(self, user_id: str) -> dict:
        """Get a specific user's profile."""
        return await self._request("GET", f"/users/{user_id}")

    async def get_direct_reports(self, manager_id: str) -> list[dict]:
        """Get direct reports for a manager."""
        data = await self._request("GET", f"/users/{manager_id}/directReports")
        return data.get("value", [])

    async def get_org_hierarchy(self, user_id: str) -> dict:
        """Get the management chain for a user."""
        return await self._request("GET", f"/users/{user_id}/manager")
