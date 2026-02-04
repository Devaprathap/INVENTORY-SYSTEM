from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Category(BaseModel):
    name:str
    description:Optional[str]=None
    is_deleted:bool=False     # to flag soft delte
    created_at: Optional[datetime]=None    # to automatically store when category was created

