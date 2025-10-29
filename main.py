from fastapi import FastAPI
from db import Base, engine
from routers import auth_router
from models.user import User
from models.roles import Role
from models.space import Space
from models.room_model import Room
from models.desk import Desk
from models.booking import Booking
from models.payments import Payment
from models.membership import Membership
from models.invoice import Invoice
from models.notification import Notification
from models.feedback import Feedback
from models.facility import Facility
from db import Base, engine
from models import (
    user, roles, booking, space, room_model, desk, payments, membership,
    invoice, notification, feedback, facility
)

print(" Creating all tables...")
Base.metadata.create_all(bind=engine)
print(" All tables created successfully!")

app = FastAPI(title="Coworking Space Management")

Base.metadata.create_all(bind=engine)

app.include_router(auth_router.router)
app.include_router(User.router)
app.include_router(Desk.router)
app.include_router(Facility.router)
app.include_router(Feedback.router)
app.include_router(Payment.router)
app.include_router(Invoice.router)
app.include_router(Notification.router)
app.include_router(Feedback.router)
app.include_router(Membership.router)
app.include_router(Booking.router)
app.include_router(Role.router)
app.include_router(Space.router)
app.include_router(Room.router)