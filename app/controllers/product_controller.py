from datetime import datetime
from app.database.mongo import database

product_collection=database["products"]
category_collection=database["categories"]

async def create_product(product):
    data=product.dict()
    category=await category_collection.find_one({                      #to make sure the category is valid and not soft deleted
        "_id":data["category_id"],
        "is_deleted":False
    })
    if not category:
        return None
    data["created_at"]=datetime.utcnow()                    # so this is to know that the creationtime is manually added
    result=await product_collection.insert_one(data)
    return str(result.inserted_id)
