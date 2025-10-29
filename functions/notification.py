from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.notification import Notification
from models.user import User
from schema.notification import NotificationCreate, NotificationUpdate


def create_notification(db: Session, notification_data: NotificationCreate):
    new_notification = Notification(
        user_id=notification_data.user_id,
        title=notification_data.title,
        message=notification_data.message,
        type=notification_data.type
    )
    db.add(new_notification)
    db.commit()
    db.refresh(new_notification)
    return new_notification


def get_all_notifications(db: Session, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Faqat admin barcha xabarlarni ko‘ra oladi "
        )
    return db.query(Notification).all()


def get_user_notifications(db: Session, user_id: int, current_user: User):
    if current_user.role.name != "admin" and current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bu xabarlar sizga tegishli emas "
        )
    return db.query(Notification).filter(Notification.user_id == user_id).all()


def get_notification_by_id(db: Session, notification_id: int, current_user: User):
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Xabar topilmadi ")

    if current_user.role.name != "admin" and notification.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Bu xabar sizga tegishli emas "
        )
    return notification


def update_notification(db: Session, notification_id: int, update_data: NotificationUpdate, current_user: User):
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Xabar topilmadi ")

    if current_user.role.name != "admin" and notification.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Siz bu xabarni tahrirlay olmaysiz "
        )

    for key, value in update_data.dict(exclude_unset=True).items():
        setattr(notification, key, value)

    db.commit()
    db.refresh(notification)
    return notification


def delete_notification(db: Session, notification_id: int, current_user: User):
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Xabar topilmadi ")

    if current_user.role.name != "admin" and notification.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Siz bu xabarni o‘chira olmaysiz "
        )

    db.delete(notification)
    db.commit()
    return {"message": "Xabar o‘chirildi ✅"}
