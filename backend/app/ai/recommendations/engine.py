from app.ai.client import ai_completion


class RecommendationEngine:
    """Generates prescriptive recommendations based on current capacity state."""

    async def generate_dashboard_insight(self, capacity_data: dict) -> str:
        """Generate the AI insight shown on the dashboard."""
        system_msg = (
            "You are a capacity planning AI advisor. Based on current team capacity data, "
            "provide ONE specific, actionable insight that a manager should act on this week. "
            "Keep it to 2-3 sentences. Be specific about teams, numbers, and actions."
        )
        return await ai_completion(system_msg, str(capacity_data), temperature=0.3)

    async def generate_cost_optimizations(self, cost_data: dict, capacity_data: dict) -> list[dict]:
        """Generate cost optimization suggestions."""
        system_msg = (
            "You are a FinOps AI advisor. Given cost and capacity data, identify the top 3 "
            "cost optimization opportunities. For each, provide: suggestion, estimated_savings (USD), "
            "confidence (0-1). Return as JSON array."
        )
        result = await ai_completion(system_msg, f"Costs: {cost_data}\nCapacity: {capacity_data}")
        import json
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return []

    async def classify_alert(self, alert_data: dict) -> dict:
        """Classify an alert and generate an AI recommendation."""
        system_msg = (
            "You are a capacity planning AI. Classify this alert and provide: "
            "1) A short classification label (e.g., 'Capacity Gap - Immediate', 'Budget Alert') "
            "2) A recommended action (1-2 sentences). Return as JSON with keys: classification, recommendation."
        )
        result = await ai_completion(system_msg, str(alert_data), temperature=0.1)
        import json
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"classification": "Unclassified", "recommendation": "Review manually"}
