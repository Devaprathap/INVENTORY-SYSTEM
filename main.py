from fastapi import FastAPI
from app.routes.category_routes import router as category_router
from app.routes.product_routes import router as product_router
from app.routes.order_routes import router as order_router

app=FastAPI(debud=True)
#adding all route groups
app.include_router(category_router)
app.include_router(product_router)
app.include_router(order_router)
