from fastapi import FastAPI

from database import Base, engine

from routers import auth
from routers import (
    auth,
    branches,
    classes,
    reservations
)


app = FastAPI(
    title="FitTrack Hub API"
)

app.include_router(auth.router)
app.include_router(branches.router)
app.include_router(classes.router)
app.include_router(reservations.router)



@app.get("/")
def home():
    return {
        "message": "FitTrack Hub API Running"
    }