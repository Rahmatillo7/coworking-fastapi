from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.auth import get_current_user
from db import get_db
from schema.space import SpaceCreate, SpaceUpdate, SpaceResponse
from functions.space import create_space,get_all_spaces,get_space_by_id,update_space,delete_space
from models.user import User

space_router = APIRouter(prefix="/spaces", tags=["Spaces"])


@space_router.post("/space/create", response_model=SpaceResponse)
def create_new_space(space: SpaceCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return create_space(db, space, current_user)


@space_router.get("/space/view/", response_model=list[SpaceResponse])
def get_spaces(db: Session = Depends(get_db)):
    return get_all_spaces(db)


@space_router.get("/space/view/{space_id}", response_model=SpaceResponse)
def get_space(space_id: int, db: Session = Depends(get_db)):
    return get_space_by_id(db, space_id)


@space_router.put("/space/update/{space_id}", response_model=SpaceResponse)
def update_space_data(space_id: int,space: SpaceUpdate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return update_space(db, space_id, space, current_user)


@space_router.delete("/space/delete/{space_id}")
def remove_space(space_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return delete_space(db, space_id, current_user)
