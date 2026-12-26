from sqlalchemy.ext.asyncio import AsyncSession

from fastapi import (
    APIRouter,
    Depends,
    status,
)

from app.dependencies import (
    get_current_user,
    get_db,
)
from app.models import User
from app.schemas import (
    UserRead,
    ProfileRead,
    ProfileUpdate,
)


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/me",
    response_model=UserRead,
    status_code=status.HTTP_200_OK,
)
async def get_me(
    current_user: User = Depends(get_current_user),
) -> UserRead:

    return current_user


@router.patch(
    "/me/profile",
    response_model=ProfileRead,
    status_code=status.HTTP_200_OK,
)
async def update_profile(
    profile_data: ProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ProfileRead:

    update_data = profile_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(current_user.profile, field, value)

    await db.commit()
    await db.refresh(current_user.profile)

    return current_user.profile
