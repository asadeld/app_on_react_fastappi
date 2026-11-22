from fastapi import FastAPI
#import auth_api, todos_api
from database import Base, en
from fastapi.middleware.cors import CORSMiddleware
from auth_api import router as auth_router
from todos_api import r as todos_router 
Base.metadata.create_all(bind = en)
app = FastAPI(title= "api")
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173'],allow_methods=['*'],allow_headers=['*'])

app.include_router(auth_router)
app.include_router(todos_router)


@app.get('/')
def root():
    return {'ok': True}