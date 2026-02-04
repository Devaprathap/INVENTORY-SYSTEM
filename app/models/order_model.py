from pydantic import BaseModel
from typing import List
from datetime import datetime


class OrderItem(BaseModel):
    product_id:str
    quantity:int
    price_at_purchase: float

class Order(BaseModel):      #for tge list of items user is buying
    items:List[OrderItem]
    total_amount:float
    created_at:datetime
