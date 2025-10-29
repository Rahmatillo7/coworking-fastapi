from sqlalchemy.orm import Session

from models.feedback import Feedback
from models.user import User
from schema.feedback import FeedbackCreate, FeedbackUpdate
from fastapi import HTTPException, status


def create_feedback(db: Session, feedback_data: FeedbackCreate, current_user: User):
    """Yangi feedback yaratish"""
    new_feedback = Feedback(
        message=feedback_data.message,
        rating=feedback_data.rating,
        user_id=current_user.id
    )
    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)
    return new_feedback


def get_all_feedbacks(db: Session):
    return db.query(Feedback).all()


def get_feedback_by_id(db: Session, feedback_id: int):
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Feedback topilmadi")
    return feedback


def update_feedback(db: Session, feedback_id: int, feedback_data: FeedbackUpdate, current_user: User):
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(status_code=404, detail="Feedback topilmadi")

    if feedback.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Faqat o‘z feedback'ingni tahrirlash mumkin")

    feedback.message = feedback_data.message
    feedback.rating = feedback_data.rating
    db.commit()
    db.refresh(feedback)
    return feedback


def delete_feedback(db: Session, feedback_id: int, current_user: User):
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(status_code=404, detail="Feedback topilmadi")

    if current_user.role != "admin" and feedback.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Bu amalni bajarish huquqing yo‘q")

    db.delete(feedback)
    db.commit()
    return {"message": "Feedback o‘chirildi"}
