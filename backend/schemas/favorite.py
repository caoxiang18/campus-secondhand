from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict


class FavoriteCreate(BaseModel):
    product_id: int


class FavoriteProductInfo(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    price: Decimal
    status: str
    image_url: Optional[str] = None
    category_id: int
    user_id: int
    created_at: datetime


class FavoriteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    product_id: int
    created_at: datetime


class FavoriteDetailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    product_id: int
    created_at: datetime
    product: FavoriteProductInfo


class FavoriteStatusResponse(BaseModel):
    product_id: int
    is_favorite: bool