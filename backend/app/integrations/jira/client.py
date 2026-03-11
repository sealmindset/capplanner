import httpx
from app.core.config import settings


class JiraClient:
    """Client for Jira REST API - pulls work items, sprints, and velocity data."""

    def __init__(self):
        self.base_url = settings.jira_url
        self.auth = (settings.jira_email, settings.jira_api_token)

    async def _request(self, method: str, path: str, **kwargs) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.request(
                method,
                f"{self.base_url}/rest/api/3{path}",
                auth=self.auth,
                headers={"Accept": "application/json"},
                **kwargs,
            )
            response.raise_for_status()
            return response.json()

    async def get_boards(self) -> list[dict]:
        """Get all Scrum/Kanban boards."""
        data = await self._request("GET", "/board")
        return data.get("values", [])

    async def get_sprints(self, board_id: int, state: str = "active,closed") -> list[dict]:
        """Get sprints for a board."""
        data = await self._request("GET", f"/board/{board_id}/sprint", params={"state": state})
        return data.get("values", [])

    async def get_sprint_report(self, board_id: int, sprint_id: int) -> dict:
        """Get sprint report with velocity data."""
        return await self._request("GET", f"/board/{board_id}/sprint/{sprint_id}/report")

    async def get_issues(self, jql: str, max_results: int = 100) -> list[dict]:
        """Search issues with JQL."""
        data = await self._request(
            "GET", "/search",
            params={"jql": jql, "maxResults": max_results},
        )
        return data.get("issues", [])

    async def get_velocity(self, board_id: int, sprints: int = 10) -> list[dict]:
        """Calculate velocity from recent sprints."""
        sprint_data = await self.get_sprints(board_id, state="closed")
        recent = sprint_data[-sprints:] if len(sprint_data) > sprints else sprint_data

        velocity = []
        for sprint in recent:
            report = await self.get_sprint_report(board_id, sprint["id"])
            velocity.append({
                "sprint_id": sprint["id"],
                "sprint_name": sprint["name"],
                "completed_points": report.get("completedIssuesEstimateSum", {}).get("value", 0),
                "committed_points": report.get("issuesNotCompletedEstimateSum", {}).get("value", 0),
            })
        return velocity
