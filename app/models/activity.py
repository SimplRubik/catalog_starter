from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey, UniqueConstraint
from app.db.base import Base

class Activity(Base):
    __table_args__ = (
        UniqueConstraint("name", name="uq_activities_name"),
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("activities.id", ondelete="SET NULL"), nullable=True, index=True)

    parent = relationship("Activity", remote_side="Activity.id", backref="children", passive_deletes=True)
