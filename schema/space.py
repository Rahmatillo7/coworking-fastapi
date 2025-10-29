from pydantic import BaseModel
from typing import Optional

class SpaceCreate(BaseModel):
    name: str
    description: Optional[str] = None
    room_id: int


class SpaceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    room_id: Optional[int] = None


class SpaceResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    room_id: int

    class Config:
        orm_mode = True
