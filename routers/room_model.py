from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from schema.room import RoomCreate, RoomResponse, RoomUpdate
from functions.room_model import create_room, get_all_rooms, get_room_by_id, update_room, delete_room

router = APIRouter(prefix="/rooms", tags=["Rooms"])

@router.post("/room/create", response_model=RoomResponse)
def create_new_room(room: RoomCreate, db: Session = Depends(get_db)):
    return create_room(db, room)

@router.get("/room/view", response_model=list[RoomResponse])
def read_all_rooms(db: Session = Depends(get_db)):
    return get_all_rooms(db)

@router.get("/room/view/{room_id}", response_model=RoomResponse)
def read_room(room_id: int, db: Session = Depends(get_db)):
    return get_room_by_id(db, room_id)

@router.put("/room/update/{room_id}", response_model=RoomResponse)
def update_existing_room(room_id: int, room: RoomUpdate, db: Session = Depends(get_db)):
    return update_room(db, room_id, room)

@router.delete("/room/delete/{room_id}")
def delete_existing_room(room_id: int, db: Session = Depends(get_db)):
    return delete_room(db, room_id)
