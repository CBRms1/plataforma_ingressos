from fastapi import APIRouter, HTTPException

from app.models import User
from app.dependencies import DBSession
from app.schemas.user import UserResponse, UserCreate
from app.schemas.login import Login, LoginResponse
from app.services import create_user, EmailAlreadyExists, authenticate, UserNotFound

router = APIRouter(prefix="/auth", tags=["AUTH"])

@router.post("/create", response_model=UserResponse, status_code=201)
async def create(data: UserCreate, db: DBSession):
    try:
        return create_user(db, data)
    except EmailAlreadyExists:
        raise HTTPException(
            status_code=409,
            detail="já existe usuário com esse email"
        )
        
@router.post("/login", response_model=LoginResponse, status_code=200)
async def login(data: Login, db: DBSession):
    try:
        return authenticate(db, data)
    except UserNotFound:
        raise HTTPException(status_code=401, detail="Crendenciais inválidas")