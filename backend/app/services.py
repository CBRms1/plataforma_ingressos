# lógica do projeto como authenticate e create_user
from sqlalchemy.orm import Session

from app.models.user import User
from app.security import verify_password, hash_password
from app.schemas.user import UserCreate

class EmailAlreadyExists(Exception):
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