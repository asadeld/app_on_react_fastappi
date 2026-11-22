from pydantic import BaseModel, EmailStr

class User_IN(BaseModel):
    email: EmailStr
    password: str

class todo_IN(BaseModel):
    title: str

class todo_OUT(BaseModel):
    title: str
    description: str
    completed: bool

