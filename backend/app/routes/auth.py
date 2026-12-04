from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["AUTH"])

@router.get("/")
async def root():
    return {"message": "auth route"}