from app.ai.client import ai_completion


class ScenarioEngine:
    """AI-powered scenario modeling engine.

    Analyzes what-if scenarios by modeling the impact of changes on
    capacity, cost, timeline, and risk.
    """

    async def parse_natural_language(self, prompt: str) -> dict:
        """Parse a natural language scenario description into structured parameters."""
        system_msg = (
            "You are a capacity planning assistant. Parse the user's what-if scenario "
            "into structured parameters. Return a JSON object with: "
            "scenario_type (hiring, reduction, reallocation, timeline, custom), "
            "changes (list of specific modifications), "
            "teams_affected (list of team names), "
            "timeline (when changes take effect)."
        )

        result = await ai_completion(system_msg, prompt, temperature=0.1)
        # Parse JSON from AI response
        import json
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"scenario_type": "custom", "raw_prompt": prompt}

    async def analyze_scenario(self, parameters: dict, current_state: dict) -> dict:
        """Run AI analysis on a scenario given current capacity state."""
        system_msg = (
            "You are a capacity planning AI. Analyze the proposed scenario against "
            "current team capacity data. Calculate impact on: "
            "1) Team utilization (% change) "
            "2) Cost (monthly delta) "
            "3) Timeline (days gained/lost) "
            "4) Risk (capacity gaps created or resolved) "
            "Provide a concise impact summary and recommendation."
        )

        user_msg = f"""
Current state:
{current_state}

Proposed scenario:
{parameters}

Analyze the impact and provide:
- Impact summary (2-3 sentences)
- Cost impact (monthly delta in USD)
- Timeline impact (days)
- Risk assessment
- Recommendation (approve/modify/reject with reasoning)
"""
        analysis = await ai_completion(system_msg, user_msg, temperature=0.2)
        return {
            "impact_summary": analysis,
            "parameters": parameters,
        }
