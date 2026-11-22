from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import User_IN
from auth import hash_password, verify_pasword, create_token, current_user
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from auth import current_user

router = APIRouter(prefix= "/api/auth", tags=["auth"])

#localhost/api/auth/registr
@router.post("/registr")
def registr(data: User_IN, db: Session = Depends(get_db)):
    if db.query(User).filter_by(email = data.email).first():
        raise HTTPException(400, "Емэйл уже занят")
    else:
        user = User(email = data.email, hashed_password  = hash_password(data.password))
        db.add(user)
        db.commit()
        db.refresh(user)
        return {"token": create_token(user.id),'type_token': 'bearer'}


@router.post("/auth")
def auth(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter_by(email = form.username).first()
    if not user or not verify_pasword(form.password, user.hashed_password):
        raise HTTPException(401, "Неверный логин или пароль")
    return {"token": create_token(user_id=user.id), "type":"Bearer" }

@router.get("/profile")
def profile( user: User = Depends(current_user)):
    return {"id": user.id, "email": user.email}

