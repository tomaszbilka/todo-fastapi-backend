from typing import Annotated
from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session
from src.config import settings

# link to creata a sqllite db in local machine
# SQL_ALCHEMY_DATABASE_URL = "sqlite:///./todosapp.db"
SQL_ALCHEMY_DATABASE_URL = f"postgresql://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"

# engine is used to open and close the connection to the database
engine = create_engine(SQL_ALCHEMY_DATABASE_URL)

# session is used to query the database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# base is used to create the models
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
db_dependency = Annotated[Session, Depends(get_db)]
