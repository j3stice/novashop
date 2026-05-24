from pydantic import BaseModel

from typing import Optional


# ------------------------
# User Schemas
# ------------------------

class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True


# ------------------------
# Product Schemas
# ------------------------

class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    image_url: Optional[str] = None
    category: str
    stock: int


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    image_url: Optional[str]
    category: str
    stock: int

    class Config:
        from_attributes = True


# ------------------------
# Order Schemas
# ------------------------

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    items: list[OrderItemCreate]


class OrderResponse(BaseModel):
    id: int
    total_price: float
    status: str

    class Config:
        from_attributes = True