from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Todo, User
from schemas import TodoIn, TodoOut
from auth import current_user

router = APIRouter(prefix="/api/todos", tags=["todos"])


@router.get("", response_model=List[TodoOut])
def list_todos(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return db.query(Todo).filter_by(owner_id=user.id).all()


@router.post("", response_model=TodoOut)
def create_todo(data: TodoIn, db: Session = Depends(get_db), user: User = Depends(current_user)):
    todo = Todo(title=data.title, owner_id=user.id)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


@router.patch("/{todo_id}", response_model=TodoOut)
def toggle_todo(todo_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    todo = db.query(Todo).filter_by(id=todo_id, owner_id=user.id).first()
    if not todo:
        raise HTTPException(404, "Не найдено")

    todo.done = not todo.done
    db.commit()
    db.refresh(todo)
    return todo


@router.delete("/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    todo = db.query(Todo).filter_by(id=todo_id, owner_id=user.id).first()
    if not todo:
        raise HTTPException(404, "Не найдено")

    db.delete(todo)
    db.commit()
    return {"ok": True}