from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import TicketType

if TYPE_CHECKING:
    from app.models.event import Event
    from app.models.order import Order

class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    ticket_type: Mapped[TicketType] = mapped_column(default=TicketType.COMMON)
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE"), index=True
    )
    event_id: Mapped[int] = mapped_column(
        ForeignKey("events.id", ondelete="RESTRICT"), index=True
    )

    order: Mapped["Order"] = relationship(back_populates="tickets")
    event: Mapped["Event"] = relationship(back_populates="tickets")