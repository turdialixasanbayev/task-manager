from fastapi import FastAPI

from app.core import settings


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    summary=settings.APP_SUMMARY,
    version=settings.APP_VERSION,
    debug=settings.APP_DEBUG,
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
)
