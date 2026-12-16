from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin


class DesignType(Base, TimestampMixin):
    __tablename__ = "design_type"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    sale_products: Mapped[list["SaleProductDesignType"]] = relationship(back_populates="design_type")


class ContentType(Base, TimestampMixin):
    __tablename__ = "content_type"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    sale_products: Mapped[list["SaleProductContentType"]] = relationship(back_populates="content_type")


class SaleStatus(Base, TimestampMixin):
    __tablename__ = "sale_status"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    sales: Mapped[list["Sale"]] = relationship(back_populates="status")
    history: Mapped[list["SaleStatusHistory"]] = relationship(back_populates="status")


class DeliveryDriver(Base, TimestampMixin):
    __tablename__ = "delivery_driver"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    sales: Mapped[list["Sale"]] = relationship(back_populates="delivery_driver")


class Seller(Base, TimestampMixin):
    __tablename__ = "seller"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    sales: Mapped[list["Sale"]] = relationship(back_populates="seller")


class SaleChannel(Base, TimestampMixin):
    __tablename__ = "sale_channel"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    sales: Mapped[list["Sale"]] = relationship(back_populates="channel")