from fastapi import HTTPException, status
import pytest
from sqlalchemy import create_engine, text, StaticPool
from sqlalchemy.orm import sessionmaker
from src.models import Todos, Users
from src.auth import bcrypt_context
from src.database import Base
from fastapi.testclient import TestClient
from src.main import app
from src.auth import get_current_user
from src.database import get_db

SQLALCHEMY_DATABASE_URL = 'sqlite:///./src/test/testdb.db'

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool              
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        
def override_get_current_user():
    return {
        'username': 'Tom',
        'user_id': 1,
        'user_role': 'admin' 
    }        
    
client = TestClient(app)

mocked_todo = {
    'title': "Learn Python",
    'description': "Need to learn every day!",
    'priority': 5,
    'complete': False,
    'owner_id': 1
}

mocked_user = {
    'email': 'test@op.pl',
    'username': 'Tom',
    'first_name': 'John',
    'last_name': 'Doe',
    'hashed_password': bcrypt_context.hash('password'),
    'is_active': True,
    'role': 'admin',
    'phone_number': 666222333
}

@pytest.fixture
def test_todo():
    todo = Todos(**mocked_todo)
    user = Users(**mocked_user)
    db = TestingSessionLocal()
    db.add(todo)
    db.add(user)
    db.commit()
    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.execute(text("DELETE FROM users;"))
        connection.commit()   
        
@pytest.fixture
def test_user():
    user = Users(**mocked_user)
    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    yield user
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM users;"))
        connection.commit()
        
app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user