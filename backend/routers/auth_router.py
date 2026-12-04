from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import UserIn
from auth import hash_password, verify_password, make_token

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register")
def register(data: UserIn, db: Session = Depends(get_db)):
    if db.query(User).filter_by(email=data.email).first():
        raise HTTPException(400, "Email уже занят")

    user = User(email=data.email, password=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)

    return {"access_token": make_token(user.id), "token_type": "bearer"}


@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter_by(email=form.username).first()
    if not user or not verify_password(form.password, user.password):
        raise HTTPException(401, "Неверный email или пароль")

    return {"access_token": make_token(user.id), "token_type": "bearer"}


@router.get("/me")
def me(user: User = Depends(current_user_dep := __import__("auth").current_user)):
    return {"id": user.id, "email": user.email}