# lógica do projeto como authenticate e create_user
from sqlalchemy.orm import Session

from app.models.user import User
from app.security import verify_password, hash_password
from app.schemas.user import UserCreate
from app.schemas.login import Login

class EmailAlreadyExists(Exception):
    pass

class UserNotFound(Exception):
    pass

def create_user(db: Session, data: UserCreate) -> User:
    exists = db.query(User).filter(User.email==data.email).first()
    if exists:
        raise EmailAlreadyExists()
    
    password_hashed = hash_password(data.password)
    user = User(
        name=data.name,
        email=data.email, 
        password=password_hashed
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user

def authenticate(db: Session, data: Login) -> User:
    user = db.query(User).filter(User.email==data.email).first()
    
    if not user:
        raise UserNotFound()
    elif not verify_password(data.password, user.password):
        raise UserNotFound()
    
    return user