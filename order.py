from pydantic import BaseModel
from typing import Literal


OrderStatus = Literal[
    "pending",
    "confirmed",
    "shipped",
    "delivered",
    "cancelled"
]


class OrderCreate(BaseModel):

    user_id: int
    total_amount: float
    status: OrderStatus = "pending"
    shipping_address: str


class OrderStatusUpdate(BaseModel):

    status: OrderStatus


class OrderItemCreate(BaseModel):

    order_id: int
    product_id: int
    quantity: int
    price: float