from datetime import date, datetime
from sqlalchemy import String, Text, Numeric, ForeignKey, Boolean, Date, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin


class Sale(Base, TimestampMixin):
    __tablename__ = "sale"

    id: Mapped[int] = mapped_column(primary_key=True)
    sale_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    client_id: Mapped[int] = mapped_column(ForeignKey("client.id", onupdate="CASCADE"), nullable=False)
    address: Mapped[str | None] = mapped_column(Text, nullable=True)
    delivery_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    subtotal: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    delivery_fee: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    total_value: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    observations: Mapped[str | None] = mapped_column(Text, nullable=True)
    observation_status: Mapped[str | None] = mapped_column(String(100), nullable=True)
    seller_pay_pending: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    neighborhood_id: Mapped[int | None] = mapped_column(ForeignKey("neighborhood.id", onupdate="CASCADE"), nullable=True)
    status_id: Mapped[int] = mapped_column(ForeignKey("sale_status.id", onupdate="CASCADE"), nullable=False)
    delivery_driver_id: Mapped[int] = mapped_column(ForeignKey("delivery_driver.id", onupdate="CASCADE"), nullable=False)
    seller_id: Mapped[int] = mapped_column(ForeignKey("seller.id", onupdate="CASCADE"), nullable=False)
    sale_channel_id: Mapped[int] = mapped_column(ForeignKey("sale_channel.id", onupdate="CASCADE"), nullable=False)

    client: Mapped["Client"] = relationship(back_populates="sales")
    neighborhood: Mapped["Neighborhood | None"] = relationship(back_populates="sales")
    status: Mapped["SaleStatus"] = relationship(back_populates="sales")
    delivery_driver: Mapped["DeliveryDriver"] = relationship(back_populates="sales")
    seller: Mapped["Seller"] = relationship(back_populates="sales")
    channel: Mapped["SaleChannel"] = relationship(back_populates="sales")

    products: Mapped[list["SaleProduct"]] = relationship(back_populates="sale", cascade="all, delete-orphan")
    status_history: Mapped[list["SaleStatusHistory"]] = relationship(back_populates="sale", cascade="all, delete-orphan")


class SaleStatusHistory(Base, TimestampMixin):
    __tablename__ = "sale_status_history"

    id: Mapped[int] = mapped_column(primary_key=True)
    sale_id: Mapped[int] = mapped_column(ForeignKey("sale.id", onupdate="CASCADE", ondelete="CASCADE"), nullable=False)
    sale_status_id: Mapped[int] = mapped_column(ForeignKey("sale_status.id", onupdate="CASCADE"), nullable=False)
    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    sale: Mapped["Sale"] = relationship(back_populates="status_history")
    status: Mapped["SaleStatus"] = relationship(back_populates="history")