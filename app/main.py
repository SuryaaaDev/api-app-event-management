from fastapi import FastAPI
from app.database import Base, engine

from app.models.user import User
from app.models.event import Event
from app.models.category import Category
from app.models.ticket import Ticket
from app.routes import ticket

from app.routes import auth, event, scan, user, category, ticket

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Event Management API")

app.include_router(auth.router)
app.include_router(user.router) 
app.include_router(event.router)
app.include_router(category.router)
app.include_router(ticket.router)

app.include_router(scan.router)
