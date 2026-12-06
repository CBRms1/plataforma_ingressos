# dependencias do projeto como get_db e verify_token
from app.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends
from typing import Annotated

def get_session() -> object:
    with SessionLocal() as session:
            yield session
            
DBSession = Annotated[Session, Depends(get_session)]