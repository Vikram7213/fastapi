from fastapi import FastAPI, HTTPException, Query, Path, Depends
from sqlalchemy.orm import Session
from dbcon import eng, local
import db

app = FastAPI()

db.Base.metadata.create_all(bind=eng)

def get_db():
    session = local()
    try:
        yield session
    finally:
        session.close()

@app.post('/create')
def add(title:str, db_session:Session=Depends(get_db)):
    new_todo = db.Todo(title=title)
    db_session.add(new_todo)
    db_session.commit()
    db_session.refresh(new_todo)
    return {"message":new_todo}

@app.get('/todos')
def get_all(db_session:Session=Depends(get_db)):
    todos = db_session.query(db.Todo).all()
    return todos

@app.get('/todo/{todo_id}')
def get_one(todo_id:int=Path(gt= -1), db_session:Session=Depends(get_db)):
    todo = db_session.query(db.Todo).filter(db.Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="todo not present")
    
    return todo

@app.put('/update/{todo_id}')
def update(todo_id:int, title:str, db_session:Session=Depends(get_db)):
    todo = db_session.query(db.Todo).filter(db.Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="todo not present")
    
    todo.title = title
    db_session.commit()
    db_session.refresh(todo)

    return {"message":"todo updated", "data":todo}

@app.delete('/del/{todo_id}')
def delete(todo_id:int, db_session:Session=Depends(get_db)):
    todo = db_session.query(db.Todo).filter(db.Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="todo not present")
    
    db_session.delete(todo)
    db_session.commit()

    return {"message":"deleted", "data":f"{todo} has been deleted"}