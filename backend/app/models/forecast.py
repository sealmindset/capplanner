import uuid
from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin


class ForecastRun(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "forecast_runs"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    team_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("teams.id"), nullable=True)
    created_by: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    forecast_start: Mapped[date] = mapped_column(Date, nullable=False)
    forecast_end: Mapped[date] = mapped_column(Date, nullable=False)
    model_version: Mapped[str] = mapped_column(String(50), default="v1")
    confidence_score: Mapped[float | None] = mapped_column(Numeric(5, 2), nullable=True)
    parameters: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="running")  # running, complete, failed

    results: Mapped[list["ForecastResult"]] = relationship(back_populates="forecast_run", lazy="selectin")


class ForecastResult(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "forecast_results"

    forecast_run_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("forecast_runs.id"), nullable=False)
    team_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("teams.id"), nullable=False)
    period_start: Mapped[date] = mapped_column(Date, nullable=False)
    period_end: Mapped[date] = mapped_column(Date, nullable=False)
    predicted_demand_hours: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    predicted_supply_hours: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    gap_hours: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    confidence_low: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    confidence_high: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    risk_level: Mapped[str] = mapped_column(String(20), default="low")
    ai_recommendation: Mapped[str | None] = mapped_column(Text, nullable=True)

    forecast_run: Mapped["ForecastRun"] = relationship(back_populates="results")
