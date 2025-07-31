from src.test import client, override_get_db, override_get_current_user, TestingSessionLocal, test_todo
from src.main import app
from fastapi import status
from src.models import Todos

def test_admin_read_all_authenticated(test_todo):
    response = client.get('/admin/todo')
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert len(body) == 1
    assert body == [
        {'id': 1,
         'priority': 5,
         'complete': False,
         'title': 'Learn Python',
         'description': 'Need to learn every day!', 
         'owner': {
            'id': 1,
            'username': 'Tom',
            'email': 'test@op.pl',
            'first_name': 'John',
            'last_name': 'Doe',
            'role': 'admin',
            'is_active': True,
            'phone_number': '666222333'
         }
        }
    ]
    
def test_admin_delete_todo_authenticated(test_todo):
    response = client.delete('/admin/todo/1')
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert body == {
        'success': 'OK'
    }
    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model is None
    
    
def test_admin_delete_todo_not_found(test_todo):
    response = client.delete('/admin/todo/111')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    body = response.json()
    assert body == {
        'detail': 'Item with id: 111 not found!'
    }
    
    