from pydantic import BaseModel
from typing import Optional

class RoomCreate(BaseModel):
    name: str
    capacity: int
    location: Optional[str] = None


class RoomUpdate(BaseModel):
    name: Optional[str] = None
    capacity: Optional[int] = None
    location: Optional[str] = None


class RoomResponse(BaseModel):
    id: int
    name: str
    capacity: int
    location: Optional[str] = None

    class Config:
        orm_mode = True
