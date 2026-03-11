import uuid

from sqlalchemy import ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin


class Scenario(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "scenarios"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_by: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="draft")  # draft, running, complete, archived
    scenario_type: Mapped[str] = mapped_column(String(50), default="custom")  # hiring, reduction, reallocation, timeline, custom
    parameters: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    results: Mapped[list["ScenarioResult"]] = relationship(back_populates="scenario", lazy="selectin")


class ScenarioResult(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "scenario_results"

    scenario_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("scenarios.id"), nullable=False)
    impact_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    capacity_impact: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    cost_impact: Mapped[float | None] = mapped_column(Numeric(12, 2), nullable=True)
    timeline_impact_days: Mapped[int | None] = mapped_column(nullable=True)
    risk_assessment: Mapped[str | None] = mapped_column(Text, nullable=True)
    ai_recommendation: Mapped[str | None] = mapped_column(Text, nullable=True)
    confidence_score: Mapped[float | None] = mapped_column(Numeric(5, 2), nullable=True)

    scenario: Mapped["Scenario"] = relationship(back_populates="results")
