from fastapi import APIRouter, HTTPException
from app.models.product_model import Product
from app.controllers.product_controller import create_product

router = APIRouter(prefix="/products",tags=["Products"])

@router.post("/")
async def add_product(product:Product):
    product_id=await create_product(product)
    if not product_id:                                               #if the category is missing or being soft deleted
        raise HTTPException(status_code=404,detail="Invalid category")
    return {"id":product_id}




