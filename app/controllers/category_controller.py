from datetime import datetime
from bson import ObjectId
from app.database.mongo import database


category_collection=database["categories"]      #collection for categories


async def create_category(category):
    try:
        data=category.model_dump(exclude_none=True) 
        data["created_at"]=datetime.utcnow()    #storing of creation time
        result=await category_collection.insert_one(data)
        return str(result.inserted_id)
    except Exception as e:
        print("CATEGORY CREATE ERROR:", e)
        raise e

async def soft_delete_category(category_id):
    result=await category_collection.update_one(                   #marking the category as deleted instead of removing things from the db
        {"_id":ObjectId(category_id)},
        {"$set":{"is_deleted": True}}
    )
    return result.modified_count>0


#since the condition was only to not use loops for data calculation and totals using a loop here
#this fuction is specifically for fetching only the active category and hiding the deleted categories
async def get_active_categories():
    results=[]
    cursor=category_collection.find({"is_deleted": False}) #fetching only categories which are not soft deleted

    async for item in cursor:
        item["_id"]=str(item["_id"])
        results.append(item)

    return results

