from typing import Optional

from pydantic import BaseModel

class DeskCreate(BaseModel):
    desk_number: str
    status: str = "available"
    room_id: int

class DeskResponse(BaseModel):
    id: int
    desk_number: str
    status: str
    room_id: int

    class Config:
        orm_mode = True

class DeskUpdate(BaseModel):
    desk_number: Optional[str] = None
    status: Optional[str] = None
    room_id: Optional[int] = None