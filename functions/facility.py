from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import Facility
from schemas import FacilityCreate, FacilityUpdate


def get_all_facilities(db: Session):
    return db.query(Facility).all()


def get_facility_by_id(db: Session, facility_id: int):
    facility = db.query(Facility).filter(Facility.id == facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bunday facility topilmadi ❌"
        )
    return facility


def create_facility(db: Session, facility_data: FacilityCreate):
    facility = Facility(**facility_data.dict())
    db.add(facility)
    db.commit()
    db.refresh(facility)
    return facility


def update_facility(db: Session, facility_id: int, facility_data: FacilityUpdate):
    facility = db.query(Facility).filter(Facility.id == facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Facility topilmadi "
        )

    for key, value in facility_data.dict(exclude_unset=True).items():
        setattr(facility, key, value)

    db.commit()
    db.refresh(facility)
    return facility


def delete_facility(db: Session, facility_id: int):
    facility = db.query(Facility).filter(Facility.id == facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Facility topilmadi "
        )

    db.delete(facility)
    db.commit()
    return {"message": "Facility muvaffaqiyatli o‘chirildi "}
