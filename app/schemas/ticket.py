from pydantic import BaseModel

class TicketCreate(BaseModel):
    event_id: int
    category_id: int
    name: str
    price: int
    stock: int


class TicketUpdate(BaseModel):
    name: str | None = None
    price: int | None = None
    stock: int | None = None
    category_id: int | None = None


class TicketResponse(BaseModel):
    id: int
    name: str
    price: int
    stock: int
    event_id: int
    category_id: int

    class Config:
        from_attributes = True
