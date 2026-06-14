from pydantic import BaseModel


class AdminDashboardResponse(BaseModel):
    user_count: int
    normal_user_count: int
    disabled_user_count: int
    admin_count: int

    category_count: int

    product_count: int
    pending_product_count: int
    on_sale_product_count: int
    trading_product_count: int
    sold_product_count: int
    rejected_product_count: int
    off_shelf_product_count: int

    order_count: int
    pending_order_count: int
    completed_order_count: int
    cancelled_order_count: int

    favorite_count: int
    message_count: int