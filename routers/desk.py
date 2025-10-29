from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from functions.booking import get_current_user
from models.user import User
from schema.desk import DeskCreate, DeskResponse
from functions.desk import create_desk,update_desk,delete_desk,get_desk, get_desks

desk_router = APIRouter(prefix="/desks", tags=["Desks"])


@desk_router.post("/desk/create", response_model=DeskResponse)
def create_one(form: DeskCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return create_desk(form, db, current_user)


@desk_router.get("/desk/view", response_model=list[DeskResponse])
def get_all(db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return get_desk(db,current_user)


@desk_router.get("/desk/view/{desk_id}", response_model=DeskResponse)
def get_one(desk_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return get_desks(desk_id, db,current_user)


@desk_router.put("/desk/update/{desk_id}")
def update_one(desk_id: int,form: DeskCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return update_desk(desk_id, form, db,current_user)


@desk_router.delete("/desk/delete/{desk_id}")
def delete_one(desk_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return delete_desk(desk_id, db,current_user)
