from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class OrderCreate(BaseModel):
    customer_email: EmailStr
    item_name: str = Field(min_length=1, max_length=200)
    quantity: int = Field(gt=0, le=10000)
    unit_price: float = Field(gt=0)


class OrderRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_email: str
    item_name: str
    quantity: int
    unit_price: float
    status: Literal["pending", "cancelled"]
    created_at: datetime
