from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.auth import get_current_user
from db import get_db
from models.user import User
from schema.notification import NotificationCreate, NotificationResponse
from functions.notification import (create_notification,get_all_notifications,
                                    get_notification_by_id,update_notification,delete_notification)

notification_router = APIRouter(prefix="/notifications", tags=["Notifications"])


@notification_router.post("/notifications/create", response_model=NotificationResponse)
def create_new_notification(request: NotificationCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    if current_user.role.name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Faqat admin bildirishnoma yubora oladi ")
    return create_notification(db, request)


@notification_router.get("/notifications/view", response_model=list[NotificationResponse])
def get_notifications(db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return get_all_notifications(db, current_user.id)


@notification_router.get("/notifications/view{notification_id}", response_model=NotificationResponse)
def get_notification_by_id_router(notification_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    notification = get_notification_by_id(db, notification_id)
    if not notification or notification.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Bildirishnoma topilmadi ")
    return notification


@notification_router.put("/notifications/update/{notification_id}", response_model=NotificationResponse)
def update_notification_router(notification_id: int,request: NotificationCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return update_notification(db, notification_id, request, current_user)


@notification_router.delete("/notifications/delete/{notification_id}")
def delete_notification_router(notification_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return delete_notification(db, notification_id, current_user)
