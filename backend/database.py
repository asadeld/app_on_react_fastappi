from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = 'sqlite:///./todo.db'
en = create_engine(DATABASE_URL, connect_args = {"check_same_thread":False})

sl = sessionmaker(bind=en, autoflush=False, autocommit=False)

Base = declarative_base()

def get_db():
    db = sl()
    try:
        yield db
    finally:
        db.close()

