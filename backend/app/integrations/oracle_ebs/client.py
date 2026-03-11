import httpx
from app.core.config import settings


class OracleEBSClient:
    """Client for Oracle EBS REST API - pulls financial data, budgets, and actuals."""

    def __init__(self):
        self.base_url = settings.oracle_ebs_url
        self.api_key = settings.oracle_ebs_api_key

    async def _request(self, method: str, path: str, **kwargs) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.request(
                method,
                f"{self.base_url}{path}",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Accept": "application/json",
                },
                **kwargs,
            )
            response.raise_for_status()
            return response.json()

    async def get_cost_centers(self) -> list[dict]:
        """Get all cost centers."""
        return await self._request("GET", "/api/cost-centers")

    async def get_budget(self, cost_center: str, period: str) -> dict:
        """Get budget for a cost center and period."""
        return await self._request(
            "GET", f"/api/budgets/{cost_center}",
            params={"period": period},
        )

    async def get_actuals(self, cost_center: str, start_date: str, end_date: str) -> dict:
        """Get actual spend for a cost center over a date range."""
        return await self._request(
            "GET", f"/api/actuals/{cost_center}",
            params={"start_date": start_date, "end_date": end_date},
        )

    async def get_labor_costs(self, department: str | None = None) -> list[dict]:
        """Get labor cost data, optionally filtered by department."""
        params = {}
        if department:
            params["department"] = department
        return await self._request("GET", "/api/labor-costs", params=params)
