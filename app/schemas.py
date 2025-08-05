from pydantic import BaseModel

class Item_create(BaseModel):
    title: str
    descr: str | None = None

class ItemRespone(BaseModel):
    id: int 
    