from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app import models


app = FastAPI()


# Create database tables
Base.metadata.create_all(
    bind=engine
)


@app.get("/")
def root():
    return {
        "message": "NovaShop API Running"
    }