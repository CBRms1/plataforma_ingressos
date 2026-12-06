from fastapi import APIRouter, HTTPException

from app.models import User
from app.dependencies import DBSession
from app.schemas.user import UserResponse, UserCreate
from app.services import create_user, EmailAlreadyExists

router = APIRouter(prefix="/auth", tags=["AUTH"])

@router.get("/")
async def root(db: DBSession):
    users = db.query(User).all()
    print(users)
    return {"message": "auth route"}

@router.post("/create", response_model=UserResponse, status_code=201)
async def create(data: UserCreate, db: DBSession):
    try:
        return create_user(db, data)
    except EmailAlreadyExists:
        raise HTTPException(
            status_code=409,
            detail="já existe usuário com esse email"
        )