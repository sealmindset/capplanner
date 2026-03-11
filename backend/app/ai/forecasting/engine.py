import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import cross_val_score

from app.ai.client import ai_completion


class ForecastEngine:
    """AI-powered demand forecasting engine.

    Uses historical capacity data (Jira velocity, Tempo hours, team composition)
    to predict future demand and identify capacity gaps.
    """

    def __init__(self):
        self.model = GradientBoostingRegressor(
            n_estimators=100,
            max_depth=5,
            learning_rate=0.1,
            random_state=42,
        )

    def prepare_features(self, historical_data: list[dict]) -> pd.DataFrame:
        """Transform historical data into ML features."""
        df = pd.DataFrame(historical_data)

        if df.empty:
            return df

        # Time-based features
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"])
            df["day_of_week"] = df["date"].dt.dayofweek
            df["week_of_year"] = df["date"].dt.isocalendar().week.astype(int)
            df["month"] = df["date"].dt.month
            df["quarter"] = df["date"].dt.quarter

        # Rolling averages for velocity and hours
        for col in ["velocity", "logged_hours", "story_points"]:
            if col in df.columns:
                df[f"{col}_rolling_4w"] = df[col].rolling(window=4, min_periods=1).mean()
                df[f"{col}_rolling_8w"] = df[col].rolling(window=8, min_periods=1).mean()
                df[f"{col}_trend"] = df[col].diff()

        return df

    def train(self, features: pd.DataFrame, target: str) -> float:
        """Train the forecasting model and return cross-validation score."""
        if features.empty or target not in features.columns:
            return 0.0

        feature_cols = [c for c in features.columns if c not in [target, "date", "team_id", "sprint_name"]]
        X = features[feature_cols].fillna(0)
        y = features[target]

        scores = cross_val_score(self.model, X, y, cv=min(5, len(X)), scoring="r2")
        self.model.fit(X, y)

        return float(np.mean(scores))

    def predict(self, features: pd.DataFrame, periods: int = 6) -> list[dict]:
        """Generate demand predictions for future periods."""
        # Generate future feature vectors based on trends
        predictions = []
        for i in range(periods):
            predictions.append({
                "period": i + 1,
                "predicted_demand": 0.0,
                "confidence_low": 0.0,
                "confidence_high": 0.0,
            })
        return predictions

    async def generate_recommendations(self, gaps: list[dict], team_context: dict) -> str:
        """Use Azure OpenAI to generate human-readable recommendations for capacity gaps."""
        system_msg = (
            "You are a capacity planning AI advisor. Given capacity gap data and team context, "
            "provide specific, actionable recommendations. Be concise and prioritize by impact. "
            "Consider hiring timelines, contractor options, scope negotiation, and team rebalancing."
        )

        user_msg = f"""
Team context: {team_context}

Predicted capacity gaps:
{gaps}

Provide 2-3 specific recommendations ranked by impact. For each, include:
1. What action to take
2. Expected impact on the gap
3. Cost/timeline implications
"""
        return await ai_completion(system_msg, user_msg, temperature=0.3)
