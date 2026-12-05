from pydantic import BaseModel
from typing import Optional, Literal


ProductStatus = Literal[
    "pending",
    "confirmed",
    "shipped",
    "delivered",
    "cancelled"
]


class ProductCreate(BaseModel):

    category_id: int
    name: str
    description: Optional[str] = None
    price: float
    stock: int = 0
    image_url: Optional[str] = None
    status: ProductStatus = "pending"


class ProductUpdate(BaseModel):

    category_id: int
    name: str
    description: Optional[str] = None
    price: float
    stock: int
    image_url: Optional[str] = None
    status: ProductStatus