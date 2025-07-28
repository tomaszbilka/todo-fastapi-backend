from fastapi import APIRouter, HTTPException, status
from src.schemas.auth import UserResponse, UpdatePasswordRequest
from src.models import Users 
from src.database import db_dependency
from src.auth.oauth2 import user_dependency, bcrypt_context

router = APIRouter(prefix='/user', tags=['user'])

@router.get('/', response_model=UserResponse)
async def get_user(user: user_dependency, db: db_dependency):
    user_id = user.get('user_id')
   
    user_model = db.query(Users).filter(Users.id == user_id).first()
    
    if not user_model:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'User with id: {user_id} not found!')
     
    return user_model

@router.put("/change_password", status_code=status.HTTP_200_OK)
async def change_password(user: user_dependency, db: db_dependency, update_password_request: UpdatePasswordRequest):
    new_password = update_password_request.new_password
    old_password = update_password_request.old_password
    user_id = user.get('user_id')
    
    user_model = db.query(Users).filter(Users.id == user_id).first()
    
    if not user_model:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'User with id: {user_id} not found!')
    
    if not bcrypt_context.verify(old_password, user_model.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Wrong password!')
    
    
    user_model.hashed_password = bcrypt_context.hash(new_password)
    
    db.add(user_model)
    db.commit()
    db.refresh(user_model)
    
    return {
        'Success': 'ok'
    }