from pydantic import BaseModel
from typing import Optional

class FacilityCreate(BaseModel):
    name: str
    description: Optional[str] = None
    space_id: int

class FacilityUpdate(BaseModel):
    name: str
    description: Optional[str] = None
    space_id: int

class FacilityResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    space_id: int

    class Config:
        orm_mode = True
