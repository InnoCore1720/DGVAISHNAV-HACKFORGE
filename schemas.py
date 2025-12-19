from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    phone: str
    password: str

class GroupCreate(BaseModel):
    name: str

class ContactCreate(BaseModel):
    name: str
    phone: str
    relationship: str
from pydantic import BaseModel
from typing import List

class FoodItem(BaseModel):
    name: str
    price: float

class FoodExpenseCreate(BaseModel):
    group_id: int
    title: str
    items: List[FoodItem]

class EqualExpenseCreate(BaseModel):
    group_id: int
    title: str
    total_amount: float
    members: List[int]
class PaymentCreate(BaseModel):
    from_user: int
    to_user: int
    amount: float


