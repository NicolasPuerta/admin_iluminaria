from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class DesignTypeBase(BaseModel):
    name: str = Field(..., max_length=50)


class DesignTypeCreate(DesignTypeBase):
    pass


class DesignTypeUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50)


class DesignTypeResponse(DesignTypeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ContentTypeBase(BaseModel):
    name: str = Field(..., max_length=50)


class ContentTypeCreate(ContentTypeBase):
    pass


class ContentTypeUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50)


class ContentTypeResponse(ContentTypeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SaleStatusBase(BaseModel):
    name: str = Field(..., max_length=50)


class SaleStatusCreate(SaleStatusBase):
    pass


class SaleStatusUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50)


class SaleStatusResponse(SaleStatusBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DeliveryDriverBase(BaseModel):
    name: str = Field(..., max_length=100)


class DeliveryDriverCreate(DeliveryDriverBase):
    pass


class DeliveryDriverUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)


class DeliveryDriverResponse(DeliveryDriverBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SellerBase(BaseModel):
    name: str = Field(..., max_length=100)


class SellerCreate(SellerBase):
    pass


class SellerUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)


class SellerResponse(SellerBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SaleChannelBase(BaseModel):
    name: str = Field(..., max_length=50)


class SaleChannelCreate(SaleChannelBase):
    pass


class SaleChannelUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50)


class SaleChannelResponse(SaleChannelBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)