from fastapi import APIRouter
from src.routes.user.index import router as user_router

router = APIRouter()

router.include_router(user_router, prefix="/users", tags=["Users"])