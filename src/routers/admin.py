from fastapi import APIRouter, HTTPException, Path, status
from src.models import Todos 
from src.schemas.todos import TodoResponse
from src.database import db_dependency
from src.auth.oauth2 import user_dependency

router = APIRouter(prefix='/admin', tags=['admin'])

@router.get("/todo", status_code=status.HTTP_200_OK, response_model=list[TodoResponse])
async def read_all(user: user_dependency, db: db_dependency):
    if user.get('user_role') != 'admin':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Authentication Failed')
    return db.query(Todos).all()

@router.delete("/todo/{todo_id}", status_code=status.HTTP_200_OK)
async def delete_todo(user: user_dependency, 
                      db: db_dependency, 
                      todo_id: int = Path(gt=0)):
    if user.get('user_role') != 'admin':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Authentication Failed')
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    
    if not todo_model:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Item with id: {todo_id} not found!')
    
    db.delete(todo_model)
    db.commit()
    
    return {
        'success': 'OK'
    }