from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from decimal import Decimal


class CityBase(BaseModel):
    name: str = Field(..., max_length=50)


class CityCreate(CityBase):
    pass


class CityUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50)


class CityResponse(CityBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class NeighborhoodBase(BaseModel):
    city_id: int
    name: str = Field(..., max_length=50)
    delivery_price: Decimal = Field(..., max_digits=10, decimal_places=2)


class NeighborhoodCreate(NeighborhoodBase):
    pass


class NeighborhoodUpdate(BaseModel):
    city_id: Optional[int] = None
    name: Optional[str] = Field(None, max_length=50)
    delivery_price: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)


class NeighborhoodResponse(NeighborhoodBase):
    id: int
    created_at: datetime
    updated_at: datetime
    city: Optional[CityResponse] = None

    model_config = ConfigDict(from_attributes=True)