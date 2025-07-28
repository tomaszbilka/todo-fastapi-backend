from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from src.models import Users
from src.schemas.auth import CreateUserRequest, UserResponse, Token
from src.database import db_dependency
from fastapi.security import OAuth2PasswordRequestForm
from src.auth.oauth2 import create_access_token, bcrypt_context, authenticate_user

router = APIRouter(prefix='/auth', tags=['auth'])

@router.post('/', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    db:db_dependency, 
    create_user_request: CreateUserRequest):
    create_user_model = Users(
        email = create_user_request.email,
        username = create_user_request.username,
        first_name = create_user_request.first_name,
        last_name = create_user_request.last_name,
        role = create_user_request.role,
        hashed_password = bcrypt_context.hash(create_user_request.password),
        is_active = True,
        phone_number = create_user_request.phone_number
    )
    
    db.add(create_user_model)
    db.commit()
    db.refresh(create_user_model)
    
    return create_user_model

@router.post('/token', response_model=Token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
    user = authenticate_user(form_data.username, form_data.password, db)
    
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Failed Authentication')
    
    token = create_access_token(user.username, user.id, user.role)
    
    return {
        'access_token': token,
        'token_type': 'bearer'
    }