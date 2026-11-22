from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import User, Todo
from schemas import User_IN
from auth import hash_password, verify_pasword, create_token, current_user
from fastapi.security import OAuth2PasswordRequestFormStrict
from auth import current_user
from typing import List
from schemas import todo_OUT, todo_IN

r = APIRouter(prefix= "/api/todos")

@r.get("", response_model = List[todo_OUT])
def List_todos(db: Session = Depends(get_db), user: User = Depends(current_user)): 
    return db.query(Todo).filter_by(user_id = user.id).all()

@r.post("", response_model = todo_OUT)
def add_todo(data: todo_IN, db: Session = Depends(get_db), user: User = Depends(current_user)):
    t = Todo(title = data.title, user_id = user.id)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

@r.delete("/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    t = db.query(Todo).filter_by(id = todo_id, user_id = user.id).first()
    if not t: 
        raise HTTPException(404, "Задача не найдена")
    db.delete(t)
    db.commit()
    return {"ok": True}

@r.patch("/{todo_id}")
def change_todo(todo_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    t = db.query(Todo).filter_by(id = todo_id, user_id = user.id).first()
    if not t:
        raise HTTPException(404, "Задача не найдена")
    t.completed = not t.completed
    db.commit()
    db.refresh(t)
    return t