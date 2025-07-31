from pydantic import BaseModel, Field
from src.schemas.auth import UserResponse

class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool  
    model_config = { 
        "json_schema_extra":{
            "example": {
                "title": "Gain new skill",
                "description": "Learn python",
                "priority": 1,
                "complete": False
            }
        }
    } 

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: int
    complete: bool 
    owner: UserResponse
    
    class Config():
        orm_mode = True
    
    