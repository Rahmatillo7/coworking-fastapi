from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from core.auth import get_current_user
from db import get_db
from models.user import User
from schema.facility import FacilityCreate, FacilityUpdate, FacilityResponse
from functions.facility import (
    get_all_facilities,
    get_facility_by_id,
    create_facility,
    update_facility,
    delete_facility
)
facillity_router = APIRouter(prefix="/facilities", tags=["Facilities"])


@facillity_router.get("/facilities/view/", response_model=List[FacilityResponse])
def get_facilities(db: Session = Depends(get_db)):
    return get_all_facilities(db)


@facillity_router.get("/facilities/view/{facility_id}", response_model=FacilityResponse)
def get_facility(facility_id: int, db: Session = Depends(get_db)):
    return get_facility_by_id(db, facility_id)


@facillity_router.post("/facilities/create/", response_model=FacilityResponse)
def add_facility(facility_data: FacilityCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return create_facility(db, facility_data, current_user)


@facillity_router.put("/facilities/update/{facility_id}", response_model=FacilityResponse)
def edit_facility(facility_id: int,facility_data: FacilityUpdate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return update_facility(db, facility_id, facility_data, current_user)


@facillity_router.delete("/facilities/delete/{facility_id}")
def remove_facility(facility_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return delete_facility(db, facility_id, current_user)
