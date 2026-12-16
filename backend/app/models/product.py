from sqlalchemy import String, Text, Numeric, ForeignKey, UniqueConstraint, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin


class Product(Base, TimestampMixin):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    manufacturing_cost: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    sale_products: Mapped[list["SaleProduct"]] = relationship(back_populates="product")


class SaleProduct(Base, TimestampMixin):
    __tablename__ = "sale_product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sale_id: Mapped[int] = mapped_column(ForeignKey("sale.id", onupdate="CASCADE", ondelete="CASCADE"), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id", onupdate="CASCADE"), nullable=False)
    quantity: Mapped[int] = mapped_column(nullable=False)
    unit_price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    unit_cost: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    design_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    content_description: Mapped[str | None] = mapped_column(Text, nullable=True)

    sale: Mapped["Sale"] = relationship(back_populates="products")
    product: Mapped["Product"] = relationship(back_populates="sale_products")
    design_types: Mapped[list["SaleProductDesignType"]] = relationship(back_populates="sale_product", cascade="all, delete-orphan")
    content_types: Mapped[list["SaleProductContentType"]] = relationship(back_populates="sale_product", cascade="all, delete-orphan")


class SaleProductDesignType(Base):
    __tablename__ = "sale_product_design_type"

    sale_product_id: Mapped[int] = mapped_column(ForeignKey("sale_product.id", onupdate="CASCADE", ondelete="CASCADE"), primary_key=True)
    design_type_id: Mapped[int] = mapped_column(ForeignKey("design_type.id", onupdate="CASCADE"), primary_key=True)

    sale_product: Mapped["SaleProduct"] = relationship(back_populates="design_types")
    design_type: Mapped["DesignType"] = relationship(back_populates="sale_products")


class SaleProductContentType(Base):
    __tablename__ = "sale_product_content_type"

    sale_product_id: Mapped[int] = mapped_column(ForeignKey("sale_product.id", onupdate="CASCADE", ondelete="CASCADE"), primary_key=True)
    content_type_id: Mapped[int] = mapped_column(ForeignKey("content_type.id", onupdate="CASCADE"), primary_key=True)

    sale_product: Mapped["SaleProduct"] = relationship(back_populates="content_types")
    content_type: Mapped["ContentType"] = relationship(back_populates="sale_products")