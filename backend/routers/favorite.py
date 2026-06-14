from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from database import get_db
from models.favorite import Favorite
from models.product import Product
from models.user import User
from routers.auth import get_current_user
from schemas.favorite import (
    FavoriteCreate,
    FavoriteDetailResponse,
    FavoriteResponse,
    FavoriteStatusResponse,
)


router = APIRouter(
    prefix="/favorites",
    tags=["收藏管理"]
)


@router.post("", response_model=FavoriteResponse)
def add_favorite(
    favorite_data: FavoriteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = db.query(Product).filter(Product.id == favorite_data.product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在"
        )

    if product.status != "on_sale":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只能收藏在售商品"
        )

    if product.user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="不能收藏自己发布的商品"
        )

    existing_favorite = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.product_id == product.id
    ).first()

    if existing_favorite:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="已经收藏过该商品"
        )

    new_favorite = Favorite(
        user_id=current_user.id,
        product_id=product.id
    )

    db.add(new_favorite)
    db.commit()
    db.refresh(new_favorite)

    return new_favorite


@router.get("/my", response_model=List[FavoriteDetailResponse])
def list_my_favorites(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    favorites = db.query(Favorite).options(
        joinedload(Favorite.product)
    ).filter(
        Favorite.user_id == current_user.id
    ).order_by(
        Favorite.created_at.desc()
    ).all()

    return favorites


@router.get("/status/{product_id}", response_model=FavoriteStatusResponse)
def check_favorite_status(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    favorite = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.product_id == product_id
    ).first()

    return {
        "product_id": product_id,
        "is_favorite": favorite is not None
    }


@router.delete("/{product_id}")
def remove_favorite(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    favorite = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.product_id == product_id
    ).first()

    if not favorite:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="收藏记录不存在"
        )

    db.delete(favorite)
    db.commit()

    return {
        "code": 200,
        "message": "取消收藏成功",
        "data": None
    }