import enum


class OrderStatus(str, enum.Enum):
    PENDING = "PENDING"
    PAID = "PAID"
    CANCELED = "CANCELED"


class TicketType(str, enum.Enum):
    COMMON = "COMMON"
    VIP = "VIP"