from typing import Optional
from pydantic import BaseModel, Field

class CreateUserRequest(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    password: str
    role: str
    phone_number: Optional[str] = None
    
class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    first_name: str
    last_name: str
    role: str    
    is_active: bool
    phone_number: Optional[str] = None
    
    class Config:
        orm_mode = True #allow transform orm into respnse class
        
class Token(BaseModel):
    access_token: str
    token_type: str
    
class UpdatePasswordRequest(BaseModel):
    old_password: str
    new_password: str = Field(min_length=4)