from fastapi import FastAPI

from app.core.config import settings
from app.schemas.root import RootResponse
from app.core.lifespan import lifespan


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    debug=settings.APP_DEBUG,
    summary=settings.APP_DESCRIPTION,
    contact={
        "name": "Turdiali Xasanbayev",
        "email": "turdialixasanbayev662@gmail.com",
        "url": "https://www.xasanbayev.uz/",
    },
    license_info={
        "name": "MIT License",
        "identifier": "MIT",
        "url": "https://opensource.org",
    },
    lifespan=lifespan,
)


# app include router kodi


@app.get("/")
async def root() -> RootResponse:
    return RootResponse()
