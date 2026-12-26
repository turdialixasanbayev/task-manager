from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
)

from app.core import settings


engine = create_async_engine(url=settings.DATABASE_URL)


AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)
