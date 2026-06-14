from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    price: Decimal = Field(..., gt=0)
    category_id: int = Field(..., gt=0)
    image_url: Optional[str] = Field(default=None, max_length=255)


class ProductUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = None
    price: Optional[Decimal] = Field(default=None, gt=0)
    category_id: Optional[int] = Field(default=None, gt=0)
    image_url: Optional[str] = Field(default=None, max_length=255)


class ProductReject(BaseModel):
    reason: str = Field(..., min_length=1, max_length=255)


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    price: Decimal
    status: str
    audit_reason: Optional[str] = None
    user_id: int
    category_id: int
    image_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime