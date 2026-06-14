from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.order import Order
from models.product import Product
from models.user import User
from routers.auth import get_current_user
from schemas.order import OrderCreate, OrderResponse


router = APIRouter(
    prefix="/orders",
    tags=["订单管理"]
)


def get_order_or_404(order_id: int, db: Session) -> Order:
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="订单不存在"
        )

    return order


@router.post("", response_model=OrderResponse)
def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = db.query(Product).filter(Product.id == order_data.product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在"
        )

    if product.status != "on_sale":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="商品不是在售状态，无法下单"
        )

    if product.user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="不能购买自己发布的商品"
        )

    existing_order = db.query(Order).filter(
        Order.product_id == product.id,
        Order.status == "pending"
    ).first()

    if existing_order:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="该商品已有待交易订单"
        )

    new_order = Order(
        product_id=product.id,
        buyer_id=current_user.id,
        seller_id=product.user_id,
        price=product.price,
        status="pending"
    )

    product.status = "trading"

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order


@router.get("/buy", response_model=List[OrderResponse])
def list_buy_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    orders = db.query(Order).filter(
        Order.buyer_id == current_user.id
    ).order_by(Order.created_at.desc()).all()

    return orders


@router.get("/sell", response_model=List[OrderResponse])
def list_sell_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    orders = db.query(Order).filter(
        Order.seller_id == current_user.id
    ).order_by(Order.created_at.desc()).all()

    return orders


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    order = get_order_or_404(order_id, db)

    if order.buyer_id != current_user.id and order.seller_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权查看该订单"
        )

    return order


@router.put("/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    order = get_order_or_404(order_id, db)

    if order.buyer_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只能由买家或管理员取消订单"
        )

    if order.status != "pending":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只有待交易订单可以取消"
        )

    product = db.query(Product).filter(Product.id == order.product_id).first()

    order.status = "cancelled"

    if product and product.status == "trading":
        product.status = "on_sale"

    db.commit()
    db.refresh(order)

    return order


@router.put("/{order_id}/complete", response_model=OrderResponse)
def complete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    order = get_order_or_404(order_id, db)

    if order.buyer_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只能由买家或管理员确认完成订单"
        )

    if order.status != "pending":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只有待交易订单可以确认完成"
        )

    product = db.query(Product).filter(Product.id == order.product_id).first()

    order.status = "completed"

    if product:
        product.status = "sold"

    db.commit()
    db.refresh(order)

    return order