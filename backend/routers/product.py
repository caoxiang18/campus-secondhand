from decimal import Decimal
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import get_db
from models.category import Category
from models.product import Product
from models.user import User
from routers.auth import get_current_user
from schemas.product import ProductCreate, ProductReject, ProductResponse, ProductUpdate


router = APIRouter(
    prefix="/products",
    tags=["商品管理"]
)


def require_admin(current_user: User):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只有管理员可以执行该操作"
        )


def get_product_or_404(product_id: int, db: Session) -> Product:
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在"
        )

    return product


@router.post("", response_model=ProductResponse)
def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    category = db.query(Category).filter(Category.id == product_data.category_id).first()

    if not category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="商品分类不存在"
        )

    new_product = Product(
        title=product_data.title,
        description=product_data.description,
        price=product_data.price,
        category_id=product_data.category_id,
        image_url=product_data.image_url,
        user_id=current_user.id,
        status="pending"
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


@router.get("", response_model=List[ProductResponse])
def list_products(
    keyword: Optional[str] = Query(default=None, description="关键词"),
    category_id: Optional[int] = Query(default=None, description="分类 ID"),
    min_price: Optional[Decimal] = Query(default=None, ge=0, description="最低价格"),
    max_price: Optional[Decimal] = Query(default=None, ge=0, description="最高价格"),
    sort: str = Query(default="new", description="排序方式：new / price_asc / price_desc"),
    db: Session = Depends(get_db)
):
    query = db.query(Product).filter(Product.status == "on_sale")

    if keyword:
        query = query.filter(Product.title.like(f"%{keyword}%"))

    if category_id:
        query = query.filter(Product.category_id == category_id)

    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    if sort == "price_asc":
        query = query.order_by(Product.price.asc())
    elif sort == "price_desc":
        query = query.order_by(Product.price.desc())
    else:
        query = query.order_by(Product.created_at.desc())

    return query.all()


@router.get("/my", response_model=List[ProductResponse])
def list_my_products(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    products = db.query(Product).filter(
        Product.user_id == current_user.id
    ).order_by(Product.created_at.desc()).all()

    return products


@router.get("/admin/all", response_model=List[ProductResponse])
def admin_list_all_products(
    status_filter: Optional[str] = Query(default=None, description="商品状态"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    query = db.query(Product)

    if status_filter:
        query = query.filter(Product.status == status_filter)

    return query.order_by(Product.created_at.desc()).all()


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = get_product_or_404(product_id, db)

    if product.status != "on_sale":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在或未上架"
        )

    return product


@router.get("/admin/{product_id}", response_model=ProductResponse)
def admin_get_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    product = get_product_or_404(product_id, db)

    return product


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = get_product_or_404(product_id, db)

    if product.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只能修改自己发布的商品"
        )

    if product.status == "sold":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="已售出的商品不能修改"
        )

    if product_data.category_id is not None:
        category = db.query(Category).filter(Category.id == product_data.category_id).first()
        if not category:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="商品分类不存在"
            )
        product.category_id = product_data.category_id

    if product_data.title is not None:
        product.title = product_data.title

    if product_data.description is not None:
        product.description = product_data.description

    if product_data.price is not None:
        product.price = product_data.price

    if product_data.image_url is not None:
        product.image_url = product_data.image_url

    # 普通用户修改商品后重新进入待审核；管理员修改不改变状态
    if current_user.role != "admin":
        product.status = "pending"
        product.audit_reason = None

    db.commit()
    db.refresh(product)

    return product


@router.put("/{product_id}/approve", response_model=ProductResponse)
def approve_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    product = get_product_or_404(product_id, db)

    if product.status == "sold":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="已售出的商品不能审核"
        )

    product.status = "on_sale"
    product.audit_reason = None

    db.commit()
    db.refresh(product)

    return product


@router.put("/{product_id}/reject", response_model=ProductResponse)
def reject_product(
    product_id: int,
    reject_data: ProductReject,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    product = get_product_or_404(product_id, db)

    if product.status == "sold":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="已售出的商品不能驳回"
        )

    product.status = "rejected"
    product.audit_reason = reject_data.reason

    db.commit()
    db.refresh(product)

    return product


@router.put("/{product_id}/off-shelf", response_model=ProductResponse)
def off_shelf_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = get_product_or_404(product_id, db)

    if product.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只能下架自己发布的商品"
        )

    if product.status == "sold":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="已售出的商品不能下架"
        )

    product.status = "off_shelf"

    db.commit()
    db.refresh(product)

    return product