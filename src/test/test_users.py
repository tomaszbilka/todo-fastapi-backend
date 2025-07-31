from src.test import client, override_get_db, override_get_current_user, TestingSessionLocal, test_todo
from fastapi import HTTPException, status
from src.main import app
from src.auth import get_current_user

def test_read_user_authenticated(test_todo):
    response = client.get('/user/')
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert body == {
        'id': 1,
        'username': 'Tom',
        'email': 'test@op.pl',
        'first_name': 'John',
        'last_name': 'Doe',
        'role': 'admin',
        'is_active': True,
        'phone_number': '666222333'
        }


def  test_change_password_authenticated(test_todo):
    request_data = {
        'old_password': 'password',
        'new_password': 'new_password'
    }
    response = client.put('/user/change_password', json=request_data)
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert body == {'Success': 'ok'}
    
def test_change_password_wrong_old_password(test_todo):
    request_data = {
        'old_password': 'wrong_password',
        'new_password': 'new_password'
    }
    response = client.put('/user/change_password', json=request_data)
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    body = response.json()
    assert body == {'detail': 'Wrong password!'}
    