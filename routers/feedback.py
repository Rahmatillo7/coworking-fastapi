from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from db import get_db
from models.user import User
from schema.feedback import FeedbackCreate, FeedbackResponse, FeedbackUpdate

from functions.booking import get_current_user
from functions.feedback import (
    create_feedback,
    get_feedback_by_id,
    update_feedback,
    delete_feedback, get_all_feedbacks
)

feedback_router = APIRouter(prefix="/feedback", tags=["Feedback"])


@feedback_router.post("/feedback/create/", response_model=FeedbackResponse)
def create_feedback_endpoint(feedback: FeedbackCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return create_feedback(feedback, db, current_user)


@feedback_router.get("/feedback/view/", response_model=List[FeedbackResponse])
def get_all_feedback(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return get_all_feedbacks(db, current_user)


@feedback_router.get("/feedback/view/{feedback_id}", response_model=FeedbackResponse)
def get_one_feedback(feedback_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return get_feedback_by_id(feedback_id, db, current_user)


@feedback_router.put("/feedback/update/{feedback_id}", response_model=FeedbackResponse)
def update_one_feedback(feedback_id: int,form: FeedbackUpdate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return update_feedback(feedback_id, form, db, current_user)


@feedback_router.delete("/feedback/delete/{feedback_id}")
def delete_one_feedback(feedback_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return delete_feedback(feedback_id, db, current_user)
