from pydantic import BaseModel

from app.core.config import settings


class RootResponse(BaseModel):
    message: str = settings.APP_DESCRIPTION
    version: str = settings.APP_VERSION
