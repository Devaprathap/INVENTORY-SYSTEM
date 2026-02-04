from datetime import datetime
from bson import ObjectId
from app.database.mongo import database, get_db_client

product_collection=database["products"]
order_collection=database["orders"]


async def create_order(order):
    client=await get_db_client()
    async with await client.start_session() as session:        #using transaction since order can have multiple items
        async with session.start_transaction():
            items_data=[]
            total=0
            for item in order.items:
                product=await product_collection.find_one(
                    {"_id":ObjectId(item.product_id)},
                    session=session
                )
                if not product:   #checking missing product
                    return None
                if product["stock_quantity"] < item.quantity:     #stock validation
                    return None
                    
                await product_collection.update_one(           # decreasing the  stock accordingly
                    {"_id":ObjectId(item.product_id)},
                    {"$inc":{"stock_quantity": -item.quantity}},
                    session=session
                )

                items_data.append(item.model_dump())
                total+=item.price_at_purchase*item.quantity

            order_record={
                "items":items_data,
                "total_amount":total,
                "created_at":datetime.utcnow()
            }

            result=await order_collection.insert_one(order_record, session=session)
            return str(result.inserted_id)

