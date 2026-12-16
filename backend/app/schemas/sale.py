from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime, date
from decimal import Decimal


class SaleStatusHistoryBase(BaseModel):
    sale_status_id: int
    changed_at: datetime


class SaleStatusHistoryCreate(SaleStatusHistoryBase):
    pass


class SaleStatusHistoryResponse(SaleStatusHistoryBase):
    id: int
    sale_id: int
    status: Optional["SaleStatusResponse"] = None

    model_config = ConfigDict(from_attributes=True)


class SaleProductBase(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    unit_price: Decimal = Field(..., max_digits=10, decimal_places=2)
    unit_cost: Decimal = Field(..., max_digits=10, decimal_places=2)
    design_description: Optional[str] = None
    content_description: Optional[str] = None
    design_type_ids: List[int] = []
    content_type_ids: List[int] = []


class SaleProductCreate(SaleProductBase):
    pass


class SaleProductUpdate(BaseModel):
    product_id: Optional[int] = None
    quantity: Optional[int] = Field(None, gt=0)
    unit_price: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)
    unit_cost: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)
    design_description: Optional[str] = None
    content_description: Optional[str] = None
    design_type_ids: Optional[List[int]] = None
    content_type_ids: Optional[List[int]] = None


class SaleProductResponse(SaleProductBase):
    id: int
    sale_id: int
    design_types: List["DesignTypeResponse"] = []
    content_types: List["ContentTypeResponse"] = []
    product: Optional["ProductResponse"] = None

    model_config = ConfigDict(from_attributes=True)


class SaleBase(BaseModel):
    client_id: int
    address: Optional[str] = None
    delivery_date: Optional[date] = None
    subtotal: Decimal = Field(..., max_digits=10, decimal_places=2)
    delivery_fee: Decimal = Field(..., max_digits=10, decimal_places=2)
    total_value: Decimal = Field(..., max_digits=10, decimal_places=2)
    observations: Optional[str] = None
    observation_status: Optional[str] = Field(None, max_length=100)
    seller_pay_pending: bool = False
    neighborhood_id: Optional[int] = None
    status_id: int
    delivery_driver_id: int
    seller_id: int
    sale_channel_id: int


class SaleCreate(SaleBase):
    sale_date: datetime
    products: List[SaleProductCreate] = []


class SaleUpdate(BaseModel):
    client_id: Optional[int] = None
    address: Optional[str] = None
    delivery_date: Optional[date] = None
    subtotal: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)
    delivery_fee: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)
    total_value: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)
    observations: Optional[str] = None
    observation_status: Optional[str] = Field(None, max_length=100)
    seller_pay_pending: Optional[bool] = None
    neighborhood_id: Optional[int] = None
    status_id: Optional[int] = None
    delivery_driver_id: Optional[int] = None
    seller_id: Optional[int] = None
    sale_channel_id: Optional[int] = None
    products: Optional[List[SaleProductCreate]] = None


class SaleResponse(SaleBase):
    id: int
    sale_date: datetime
    created_at: datetime
    updated_at: datetime
    client: Optional["ClientResponse"] = None
    neighborhood: Optional["NeighborhoodResponse"] = None
    status: Optional["SaleStatusResponse"] = None
    delivery_driver: Optional["DeliveryDriverResponse"] = None
    seller: Optional["SellerResponse"] = None
    channel: Optional["SaleChannelResponse"] = None
    products: List[SaleProductResponse] = []
    status_history: List[SaleStatusHistoryResponse] = []

    model_config = ConfigDict(from_attributes=True)


# Forward references
from app.schemas.client import ClientResponse
from app.schemas.location import NeighborhoodResponse
from app.schemas.reference import (
    SaleStatusResponse,
    DeliveryDriverResponse,
    SellerResponse,
    SaleChannelResponse,
    DesignTypeResponse,
    ContentTypeResponse,
)
from app.schemas.product import ProductResponse

SaleStatusHistoryResponse.model_rebuild()
SaleProductResponse.model_rebuild()
SaleResponse.model_rebuild()