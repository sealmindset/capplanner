import uuid
from datetime import date

from sqlalchemy import Date, ForeignKey, Integer, Numeric, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, UUIDMixin, TimestampMixin


class CapacitySnapshot(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "capacity_snapshots"

    team_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("teams.id"), nullable=False)
    snapshot_date: Mapped[date] = mapped_column(Date, nullable=False)
    sprint_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    total_headcount: Mapped[int] = mapped_column(Integer, default=0)
    available_hours: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    allocated_hours: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    logged_hours: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    utilization_percent: Mapped[float] = mapped_column(Numeric(5, 2), default=0)
    velocity: Mapped[float | None] = mapped_column(Numeric(10, 2), nullable=True)
    story_points_completed: Mapped[int | None] = mapped_column(Integer, nullable=True)


class Allocation(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "allocations"

    team_member_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("team_members.id"), nullable=False)
    project_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    allocation_percent: Mapped[int] = mapped_column(Integer, default=100)
