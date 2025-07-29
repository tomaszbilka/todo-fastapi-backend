import pytest
from sqlalchemy import StaticPool, create_engine, text
from sqlalchemy.orm import sessionmaker
from src.auth import get_current_user
from src.database import Base, get_db
from src.main import app
from fastapi.testclient import TestClient
from fastapi import status
from src.models import Todos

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
        

# mock dependencies in testing        
app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)

mocked_todo = {
    'title': "Learn Python",
    'description': "Need to learn every day!",
    'priority': 5,
    'complete': False,
    'owner_id': 1
}

@pytest.fixture
def test_todo():
    todo = Todos(**mocked_todo)
    db = TestingSessionLocal()
    db.add(todo)
    db.commit()
    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()

def test_read_all_authenticated(test_todo):
    response = client.get('/todos')
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert len(body) == 1
    assert body[0]['title'] == mocked_todo['title']
    assert body[0]['description'] == mocked_todo['description']
    assert body[0]['priority'] == mocked_todo['priority']
    assert body[0]['complete'] == mocked_todo['complete']
    assert body[0]['owner_id'] == mocked_todo['owner_id']