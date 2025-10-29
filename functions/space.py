from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.space import Space
from schema.space import SpaceCreate, SpaceUpdate

def create_space(db: Session, space_data: SpaceCreate):
    existing_space = db.query(Space).filter(Space.name == space_data.name).first()
    if existing_space:
        raise HTTPException(status_code=400, detail="Bu nomdagi joy allaqachon mavjud ")

    new_space = Space(**space_data.dict())
    db.add(new_space)
    db.commit()
    db.refresh(new_space)
    return new_space


def get_all_spaces(db: Session):
    return db.query(Space).all()


def get_space_by_id(db: Session, space_id: int):
    space = db.query(Space).filter(Space.id == space_id).first()
    if not space:
        raise HTTPException(status_code=404, detail="Joy topilmadi ")
    return space


def update_space(db: Session, space_id: int, space_data: SpaceUpdate):
    space = db.query(Space).filter(Space.id == space_id).first()
    if not space:
        raise HTTPException(status_code=404, detail="Joy topilmadi ")

    for key, value in space_data.dict(exclude_unset=True).items():
        setattr(space, key, value)

    db.commit()
    db.refresh(space)
    return space


def delete_space(db: Session, space_id: int):
    space = db.query(Space).filter(Space.id == space_id).first()
    if not space:
        raise HTTPException(status_code=404, detail="Joy topilmadi ")

    db.delete(space)
    db.commit()
    return {"message": "Joy muvaffaqiyatli o‘chirildi ✅"}
