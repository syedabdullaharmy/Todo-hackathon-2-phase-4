from fastapi import APIRouter, HTTPException, Query, status
from sqlmodel import select
from typing import List, Optional
from ..models.task import Task, TaskCreate, TaskUpdate
from .deps import SessionDep, CurrentUserDep

router = APIRouter(redirect_slashes=False)

@router.get("", response_model=List[Task])
async def list_tasks(
    current_user: CurrentUserDep,
    session: SessionDep,
    status: Optional[str] = Query(None, regex="^(all|pending|completed)$")
):
    query = select(Task).where(Task.user_id == current_user)

    if status == "pending":
        query = query.where(Task.completed == False)
    elif status == "completed":
        query = query.where(Task.completed == True)

    results = await session.execute(query)
    return results.scalars().all()

@router.post("", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(
    current_user: CurrentUserDep,
    task_in: TaskCreate,
    session: SessionDep
):
    try:
        print(f"DEBUG: Creating task for user {current_user}")
        task = Task(**task_in.model_dump(), user_id=current_user)
        session.add(task)
        await session.commit()
        await session.refresh(task)
        print(f"DEBUG: Task created successfully: {task.id}")
        return task
    except Exception as e:
        import traceback
        print(f"ERROR creating task: {str(e)}")
        traceback.print_exc()
        await session.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Database error during task creation: {str(e)}"
        )

@router.get("/{id}", response_model=Task)
async def get_task(
    id: int,
    current_user: CurrentUserDep,
    session: SessionDep
):
    task = await session.get(Task, id)
    if not task or task.user_id != current_user:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{id}", response_model=Task)
async def update_task(
    id: int,
    current_user: CurrentUserDep,
    task_in: TaskUpdate,
    session: SessionDep
):
    task = await session.get(Task, id)
    if not task or task.user_id != current_user:
        raise HTTPException(status_code=404, detail="Task not found")

    update_data = task_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(task, key, value)

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    id: int,
    current_user: CurrentUserDep,
    session: SessionDep
):
    task = await session.get(Task, id)
    if not task or task.user_id != current_user:
        raise HTTPException(status_code=404, detail="Task not found")

    await session.delete(task)
    await session.commit()
    return None

@router.patch("/{id}/complete", response_model=Task)
async def toggle_complete(
    id: int,
    current_user: CurrentUserDep,
    session: SessionDep,
    completed: Optional[bool] = None
):
    task = await session.get(Task, id)
    if not task or task.user_id != current_user:
        raise HTTPException(status_code=404, detail="Task not found")

    if completed is not None:
        task.completed = completed
    else:
        task.completed = not task.completed
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
