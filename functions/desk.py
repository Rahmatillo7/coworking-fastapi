from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from db import get_db
from models.desk import Desk
from schema.desk import DeskCreate, DeskUpdate


def create_desk(desk: DeskCreate, db: Session = Depends(get_db)) -> Desk:
    new_desk = Desk(
        name=desk.name,
        room_id=desk.room_id,
        is_available=desk.is_available
    )
    db.add(new_desk)
    db.commit()
    db.refresh(new_desk)
    return new_desk


def get_de1sks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[Desk]:
    return db.query(Desk).offset(skip).limit(limit).all()


def get_desk(desk_id: int, db: Session = Depends(get_db)) -> Desk:
    desk = db.query(Desk).filter(Desk.id == desk_id).first()
    if not desk:
        raise HTTPException(status_code=404, detail="Desk not found")
    return desk


def update_desk(desk_id: int, desk: DeskUpdate, db: Session = Depends(get_db)) -> Desk:
    db_desk = db.query(Desk).filter(Desk.id == desk_id).first()
    if not db_desk:
        raise HTTPException(status_code=404, detail="Desk not found")
    if desk.name is not None:
        db_desk.name = desk.name
    if desk.room_id is not None:
        db_desk.room_id = desk.room_id
    if desk.is_available is not None:
        db_desk.is_available = desk.is_available
    db.commit()
    db.refresh(db_desk)
    return db_desk


def delete_desk(desk_id: int, db: Session = Depends(get_db)) -> dict:
    db_desk = db.query(Desk).filter(Desk.id == desk_id).first()
    if not db_desk:
        raise HTTPException(status_code=404, detail="Desk not found")
    db.delete(db_desk)
    db.commit()
    return {"detail": "Desk deleted successfully"}
