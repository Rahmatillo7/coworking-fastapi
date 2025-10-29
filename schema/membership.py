from typing import Optional

from pydantic import BaseModel
from datetime import datetime

class MembershipCreate(BaseModel):
    user_id: int
    plan_type: str
    start_date: datetime
    end_date: datetime


class MembershipUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    duration_days: Optional[int] = None
    description: Optional[str] = None

class MembershipResponse(BaseModel):
    id: int
    user_id: int
    plan_type: str
    start_date: datetime
    end_date: datetime

    class Config:
        orm_mode = True

