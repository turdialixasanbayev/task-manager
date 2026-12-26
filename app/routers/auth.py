from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from fastapi.security import OAuth2PasswordRequestForm

from fastapi.concurrency import run_in_threadpool

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from sqlalchemy.exc import IntegrityError

from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db
from app.models import (
    User,
    Profile,
)
from app.schemas import (
    UserCreate,
    UserRead,
    Token,
)
from app.core import (
    hash_password,
    verify_password,
    create_access_token,
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


existing_exception = HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail="Email already registered",
)


@router.post(
    "/register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
async def register(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db),
) -> UserRead:
    
    result = await db.execute(
        select(User).where(User.email == user_data.email)
    )

    existing_user = result.scalar_one_or_none()

    if existing_user is not None:
        raise existing_exception

    user = User(
        email=user_data.email,
        hashed_password=await run_in_threadpool(hash_password, user_data.password),
    )

    user.profile = Profile()

    db.add(user)

    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()

        raise existing_exception

    result = await db.execute(
        select(User)
        .options(selectinload(User.profile))
        .where(User.id == user.id)
    )

    user = result.scalar_one()

    return user


@router.post(
    "/login",
    response_model=Token,
    status_code=status.HTTP_200_OK,
)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
) -> Token:

    result = await db.execute(
        select(User).where(User.email == form_data.username.strip().lower())
    )

    user = result.scalar_one_or_none()

    if user is None or not await run_in_threadpool(
        verify_password,
        form_data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(subject=str(user.id))

    return Token(
        access_token=access_token,
        token_type="bearer",
    )
