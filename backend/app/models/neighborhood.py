from sqlalchemy import String, Numeric, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin


class Neighborhood(Base, TimestampMixin):
    __tablename__ = "neighborhood"

    id: Mapped[int] = mapped_column(primary_key=True)
    city_id: Mapped[int] = mapped_column(ForeignKey("city.id", onupdate="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    delivery_price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    city: Mapped["City"] = relationship(back_populates="neighborhoods")
    sales: Mapped[list["Sale"]] = relationship(back_populates="neighborhood")

    __table_args__ = (UniqueConstraint("city_id", "name", name="uq_neighborhood_city_name"),)