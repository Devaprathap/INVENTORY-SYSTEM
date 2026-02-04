from fastapi import APIRouter
from app.models.order_model import Order
from app.controllers.order_controller import create_order

router=APIRouter(prefix="/orders",tags=["Orders"])


@router.post("/")
async def place_order(order: Order):
    new_order=await create_order(order)                 #controller will handles stocks and order save
    return {"id":new_order}
