from datetime import date, time
from decimal import Decimal
from typing import TYPE_CHECKING

import sqlalchemy as sa
from sqlalchemy import ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.ticket import Ticket
    from app.models.user import User

class Event(Base):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)
    local: Mapped[str] = mapped_column(String(255))
    event_date: Mapped[date]
    event_time: Mapped[time]
    sales_open: Mapped[bool] = mapped_column(default=True, server_default=sa.true())
    common_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    vip_price: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    capacity: Mapped[int]
    organizer_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), index=True
    )

    organizer: Mapped["User"] = relationship(back_populates="events")
    tickets: Mapped[list["Ticket"]] = relationship(back_populates="event")