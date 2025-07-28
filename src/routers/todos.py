from fastapi import APIRouter, HTTPException, Path, status
from src.models import Todos 
from src.schemas.todos import TodoRequest, TodoResponse
from src.database import db_dependency
from src.auth.oauth2 import user_dependency

router = APIRouter(prefix='/todos', tags=['todos'])

@router.get("/", status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency, 
                   db: db_dependency):
    return db.query(Todos).filter(Todos.owner_id == user.get('user_id')).all()

@router.get('/{todo_id}', status_code=status.HTTP_200_OK, response_model=TodoResponse)
async def get_todo(user: user_dependency,
                   db: db_dependency, 
                   todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id == user.get('user_id')).first()
    
    if not todo_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Item with id: {todo_id} not found!')
    
    return todo_model

@router.post('/', status_code=status.HTTP_201_CREATED, response_model=TodoResponse)
async def create_todo(user: user_dependency,
                      db: db_dependency, 
                      todo_request: TodoRequest):
    
    todo_model = Todos(
        title = todo_request.title,
        description = todo_request.description,
        priority = todo_request.priority,
        complete = todo_request.complete,
        owner_id = user.get('user_id')
    )
    
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    
    return todo_model
    
@router.put('/{todo_id}', status_code=status.HTTP_200_OK, response_model=TodoResponse)
async def update_todo(user: user_dependency,
                      db: db_dependency, 
                      todo_request: TodoRequest,
                      todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id == user.get('user_id')).first()
    
    if not todo_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Item with id: {todo_id} not found!')
    
    todo_model.title = todo_request.title
    todo_model.description = todo_request.description
    todo_model.priority = todo_request.priority
    todo_model.complete = todo_request.complete
    
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    
    return todo_model
    
@router.delete('/{todo_id}', status_code=status.HTTP_200_OK)
async def delete_todo(user: user_dependency,
                      db: db_dependency,
                      todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id == user.get('user_id')).first()
    
    if not todo_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Item with id: {todo_id} not found!')
    
    db.delete(todo_model)
    db.commit()
    
    return {
        'success': 'OK'
    }