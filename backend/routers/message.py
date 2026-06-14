from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from database import get_db
from models.message import Message
from models.product import Product
from models.user import User
from routers.auth import get_current_user
from schemas.message import MessageCreate, MessageDetailResponse, MessageResponse


router = APIRouter(
    prefix="/messages",
    tags=["留言管理"]
)


@router.post("", response_model=MessageResponse)
def create_message(
    message_data: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = db.query(Product).filter(Product.id == message_data.product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在"
        )

    if product.status != "on_sale":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只能给在售商品留言"
        )

    new_message = Message(
        product_id=product.id,
        user_id=current_user.id,
        content=message_data.content
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    return new_message


@router.get("/product/{product_id}", response_model=List[MessageDetailResponse])
def list_product_messages(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在"
        )

    messages = db.query(Message).options(
        joinedload(Message.user)
    ).filter(
        Message.product_id == product_id
    ).order_by(
        Message.created_at.asc()
    ).all()

    return messages


@router.get("/my", response_model=List[MessageResponse])
def list_my_messages(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    messages = db.query(Message).filter(
        Message.user_id == current_user.id
    ).order_by(
        Message.created_at.desc()
    ).all()

    return messages


@router.delete("/{message_id}")
def delete_message(
    message_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    message = db.query(Message).filter(Message.id == message_id).first()

    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="留言不存在"
        )

    if message.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只能删除自己的留言"
        )

    db.delete(message)
    db.commit()

    return {
        "code": 200,
        "message": "留言删除成功",
        "data": None
    }