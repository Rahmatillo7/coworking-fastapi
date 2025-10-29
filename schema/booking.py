from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BookingCreate(BaseModel):
    user_id: int
    room_id: Optional[int]
    desk_id: Optional[int]
    start_date: datetime
    end_date: datetime
    price: float

class BookingResponse(BaseModel):
    id: int
    user_id: int
    room_id: Optional[int]
    desk_id: Optional[int]
    start_date: datetime
    end_date: datetime
    status: str
    price: float

    class Config:
        orm_mode = True
    