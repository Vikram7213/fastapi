from fastapi import FastAPI
from dbcon import eng
import db

app = FastAPI()

@app.on_event("startup")
def startup_event():
    db.Base.metadata.create_all(bind=eng)

@app.get("/")
def fast():
    return {"message": "mysql connected successfully"}