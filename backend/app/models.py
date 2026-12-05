from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base

class Shipment(Base):
    __tablename__ = "shipments"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    tracking_code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    recipient: Mapped[str] = mapped_column(String(120))
    destination: Mapped[str] = mapped_column(String(240))
    status: Mapped[str] = mapped_column(String(32), default="CREATED")
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())
