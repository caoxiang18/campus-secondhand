from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.category import Category
from models.favorite import Favorite
from models.message import Message
from models.order import Order
from models.product import Product
from models.user import User
from routers.auth import get_current_user
from schemas.admin import AdminDashboardResponse


router = APIRouter(
    prefix="/admin",
    tags=["后台统计"]
)


def require_admin(current_user: User):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只有管理员可以执行该操作"
        )


@router.get("/dashboard", response_model=AdminDashboardResponse)
def get_dashboard_statistics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    return {
        "user_count": db.query(User).count(),
        "normal_user_count": db.query(User).filter(User.status == "normal").count(),
        "disabled_user_count": db.query(User).filter(User.status == "disabled").count(),
        "admin_count": db.query(User).filter(User.role == "admin").count(),

        "category_count": db.query(Category).count(),

        "product_count": db.query(Product).count(),
        "pending_product_count": db.query(Product).filter(Product.status == "pending").count(),
        "on_sale_product_count": db.query(Product).filter(Product.status == "on_sale").count(),
        "trading_product_count": db.query(Product).filter(Product.status == "trading").count(),
        "sold_product_count": db.query(Product).filter(Product.status == "sold").count(),
        "rejected_product_count": db.query(Product).filter(Product.status == "rejected").count(),
        "off_shelf_product_count": db.query(Product).filter(Product.status == "off_shelf").count(),

        "order_count": db.query(Order).count(),
        "pending_order_count": db.query(Order).filter(Order.status == "pending").count(),
        "completed_order_count": db.query(Order).filter(Order.status == "completed").count(),
        "cancelled_order_count": db.query(Order).filter(Order.status == "cancelled").count(),

        "favorite_count": db.query(Favorite).count(),
        "message_count": db.query(Message).count(),
    }