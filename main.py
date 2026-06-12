from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from database import Base, engine

from routers import user, food
import models
from database import engine


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

app.include_router(user.router)

app.include_router(food.router)

# app.include_router(payment.router)

