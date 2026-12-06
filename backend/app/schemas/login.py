from pydantic import BaseModel, EmailStr

class Login(BaseModel):
    email: EmailStr
    password: str
    
class LoginResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    
    model_config = {"from_attributes": True}