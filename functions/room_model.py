from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.room_model import Room
from schema.room import RoomCreate, RoomUpdate

def create_room(db: Session, room_data: RoomCreate):
    existing_room = db.query(Room).filter(Room.name == room_data.name).first()
    if existing_room:
        raise HTTPException(status_code=400, detail="Bu nomdagi xona allaqachon mavjud ")

    new_room = Room(**room_data.dict())
    db.add(new_room)
    db.commit()
    db.refresh(new_room)
    return new_room


def get_all_rooms(db: Session):
    return db.query(Room).all()


def get_room_by_id(db: Session, room_id: int):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Xona topilmadi ")
    return room


def update_room(db: Session, room_id: int, room_data: RoomUpdate):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Xona topilmadi ")

    for key, value in room_data.dict(exclude_unset=True).items():
        setattr(room, key, value)

    db.commit()
    db.refresh(room)
    return room


def delete_room(db: Session, room_id: int):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Xona topilmadi ❌")

    db.delete(room)
    db.commit()
    return {"message": "Xona muvaffaqiyatli o‘chirildi ✅"}
