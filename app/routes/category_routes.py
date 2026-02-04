from fastapi import APIRouter, HTTPException
from app.models.category_model import Category
from app.controllers.category_controller import create_category, soft_delete_category
from app.controllers.category_controller import get_active_categories


router=APIRouter(prefix="/categories",tags=["Categories"])


@router.post("/")
async def add_category(category:Category):
    new_id=await create_category(category)
    return {"id":new_id}

@router.delete("/{category_id}")
async def delete_category(category_id: str):
    removed=await soft_delete_category(category_id)              #soft delete instead of removing data
    if not removed:
        raise HTTPException(status_code=404,detail="Category not found")
    return {"message":"Category removed"}

@router.get("/")
async def list_categories():
    categories=await get_active_categories()
    return categories

