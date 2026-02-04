from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Product(BaseModel):
    name:str
    sku:str          #StockKeepingUnit
    category_id:str     #to link the product to the category
    price: float
    stock_quantity:int
    created_at: Optional[datetime]=None
    updated_at:Optional[datetime]=None      #to fill when something is updated
