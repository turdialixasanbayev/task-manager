from fastapi import APIRouter, Depends, status, Query, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select, func

from app.schemas import TaskCreate, TaskRead, TaskList
from app.dependencies import get_current_user
from app.models import Task, User, TaskStatus
from app.database import get_db


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"],
)


@router.post(
    "",
    response_model=TaskRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_task(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TaskRead:

    task = Task(
        title=task_data.title,
        description=task_data.description,
        due_date=task_data.due_date,
        owner_id=current_user.id,
    )

    db.add(task)

    await db.commit()
    await db.refresh(task)

    return task


@router.get(
    "",
    response_model=TaskList,
    status_code=status.HTTP_200_OK,
)
async def get_tasks(
    status_filter: TaskStatus | None = Query(default=None, alias="status"),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TaskList:

    filters = [Task.owner_id == current_user.id]

    if status_filter is not None:
        filters.append(Task.status == status_filter)

    count_result = await db.execute(
        select(func.count(Task.id)).where(*filters)
    )

    total = count_result.scalar_one()

    result = await db.execute(
        select(Task)
        .where(*filters)
        .order_by(Task.created_at.desc())
        .limit(limit)
        .offset(offset)
    )

    tasks = result.scalars().all()

    return TaskList(
        items=tasks,
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{task_id}",
    response_model=TaskRead,
    status_code=status.HTTP_200_OK,
)
async def get_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TaskRead:

    result = await db.execute(
        select(Task).where(
            Task.id == task_id,
            Task.owner_id == current_user.id,
        )
    )

    task = result.scalar_one_or_none()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return task
