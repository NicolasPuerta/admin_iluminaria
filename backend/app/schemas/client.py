from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class ClientBase(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    phone_number: str = Field(..., max_length=20)


class ClientCreate(ClientBase):
    pass


class ClientUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    phone_number: Optional[str] = Field(None, max_length=20)


class ClientResponse(ClientBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)