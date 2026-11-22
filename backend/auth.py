from passlib.context import CryptContext
import jwt
from fastapi import HTTPException, Depends
from database import get_db
from models import User
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from datetime import datetime, timedelta


a = CryptContext(schemes= ["bcrypt"])
login = OAuth2PasswordBearer(tokenUrl= "/api/auth/auth")

def hash_password(password:str) -> str:
    return a.hash(password)

def verify_pasword(password:str, hash_password:str)-> bool:
    return a.verify(password, hash_password)

def create_token(user_id: int)-> str:
    return jwt.encode({"sub":str(user_id), "exp": datetime.utcnow() + timedelta(hours=1)},'qwertyuiopasdfghjklzxcvbnmsdfgbhnjkmkl', algorithm="HS256") #asfkljafkljsdgklsdjgklsjdg

def current_user(token:str = Depends(login), db:Session = Depends(get_db))->User:
    try: 
        
        user_id = int(jwt.decode(token=token, key="qwertyuiopasdfghjklzxcvbnmsdfgbhnjkmkl",algorithms= "HS256")['sub']) #sdfgsdgklsdmgklsdgnmsdklg
        print(user_id)
    except:
        raise HTTPException(401, 'неверный токен')
    
    b = db.get(User, user_id)
    if not b: 
        raise HTTPException(401, "Пользователь не найден")
    else:
        return b

