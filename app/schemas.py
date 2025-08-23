from pydantic import BaseModel
from datetime import datetime

class CreateProduct(BaseModel):
    name: str
    description: str
    price: int
    image_url: str
    stock: int
    category: int


class CreateCategory(BaseModel):
    name: str
    parent_id: int | None


class CreateUser(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class ReviewCreate(BaseModel):
    comment: str
    grade: float

class ReviewResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    comment: str
    grade: float
    comment_date: datetime
    is_active: bool
    
    class Config:
        from_attributes = True
