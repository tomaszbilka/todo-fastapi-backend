from src.auth.oauth2 import create_access_token, get_current_user
from src.test import TestingSessionLocal, test_user
from src.auth import authenticate_user
from jose import jwt
from datetime import timedelta
from src.config import settings
import pytest
from fastapi import HTTPException, status

def test_authenticate_user(test_user):
    db = TestingSessionLocal()
    authenticated_user = authenticate_user(test_user.username, 'password', db)
    assert authenticated_user is not None
    assert authenticated_user.username == test_user.username

    non_authenticated_user = authenticate_user('non_existing_user', 'password', db)
    assert non_authenticated_user is False
    
    wrong_password_user = authenticate_user(test_user.username, 'wrong_password', db)
    assert wrong_password_user is False


def test_create_access_token(test_user):
    username = test_user.username
    user_id = test_user.id
    user_role = test_user.role
    expires_delta = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(username, user_id, user_role, expires_delta)
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.JWT_ALGORITHM], options={"verify_signature": False})
    assert payload.get('sub') == username
    assert payload.get('id') == user_id
    assert payload.get('role') == user_role
    assert payload.get('exp') is not None
    
@pytest.mark.asyncio
async def test_get_current_user(test_user):
    encode = {'sub': test_user.username, 'id': test_user.id, 'role': test_user.role}
    token = jwt.encode(encode, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    
    user = await get_current_user(token)
    
@pytest.mark.asyncio
async def test_get_current_user_missing_payload(test_user):
    encode = {'sub': test_user.username}
    token = jwt.encode(encode, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    
    with pytest.raises(HTTPException) as e:
        await get_current_user(token)
        
    assert e.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert e.value.detail == 'Could not validate credentials'