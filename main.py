from fastapi import FastAPI
from routes import notes_routes 
from routes import auth_route
from db.db import Base , engine
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Go to /docs to see the API documentation."}


app.include_router(router=notes_routes.router)



