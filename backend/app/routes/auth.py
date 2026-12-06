from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends

from app.models import User
from app.dependencies import get_session

router = APIRouter(prefix="/auth", tags=["AUTH"])

DBSession = Annotated[Session, Depends(get_session)]

@router.get("/")
async def root(db: DBSession):
    users = db.query(User).all()
    print(users)
    return {"message": "auth route"}