import httpx
from app.core.config import settings


class TempoClient:
    """Client for Tempo Timesheets API - pulls logged hours and work schedules."""

    def __init__(self):
        self.base_url = settings.tempo_base_url or "https://api.tempo.io/4"
        self.api_token = settings.tempo_api_token

    async def _request(self, method: str, path: str, **kwargs) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.request(
                method,
                f"{self.base_url}{path}",
                headers={
                    "Authorization": f"Bearer {self.api_token}",
                    "Accept": "application/json",
                },
                **kwargs,
            )
            response.raise_for_status()
            return response.json()

    async def get_worklogs(self, start_date: str, end_date: str, account_id: str | None = None) -> list[dict]:
        """Get worklogs (timesheet entries) for a date range."""
        params = {"from": start_date, "to": end_date}
        if account_id:
            params["accountId"] = account_id
        data = await self._request("GET", "/worklogs", params=params)
        return data.get("results", [])

    async def get_user_schedule(self, account_id: str, start_date: str, end_date: str) -> dict:
        """Get a user's work schedule (available hours)."""
        return await self._request(
            "GET", f"/user-schedule/{account_id}",
            params={"from": start_date, "to": end_date},
        )

    async def get_team_logged_hours(self, team_id: str, start_date: str, end_date: str) -> float:
        """Calculate total logged hours for a team over a period."""
        worklogs = await self.get_worklogs(start_date, end_date)
        # Filter by team and sum hours
        return sum(w.get("timeSpentSeconds", 0) / 3600 for w in worklogs)

    async def get_accounts(self) -> list[dict]:
        """Get Tempo accounts (projects/categories for time tracking)."""
        data = await self._request("GET", "/accounts")
        return data.get("results", [])
