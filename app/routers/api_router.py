from fastapi import APIRouter

from app.core import settings

from .auth import router as auth_router
from .user import router as user_router
from .task import router as task_router


general_api_router = APIRouter(
    prefix=f"/api/{settings.API_VERSION}",
)


general_api_router.include_router(auth_router)
general_api_router.include_router(user_router)
general_api_router.include_router(task_router)
