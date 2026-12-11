# Handles /api/v1/exercises (and the legacy /api/exercises alias)
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from db.connection import get_db
from db.models import User, Exercise, superSet, Workout
from schemas import WorkoutCreate, WorkoutRead, WorkoutUpdate
from security import require_basic_auth

router = APIRouter(
    tags=["Workouts v1"],
    # dependencies=[Depends(require_basic_auth)],
    responses={401: {"description": "Missing or invalid Basic credentials"}},
)

def get_workouts_v1(
    db: Session, name: str | None, page: int
) -> list[Workout]:
    page_size = 10
    query = db.query(Workout)

    if name is not None:
        query = query.filter(Workout.name.ilike(f"%{name}%"))

    # ID is a tie-breaker so pages are stable when names match
    return (
        query.order_by(Workout.name.asc(), Workout.id.asc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

@router.get(
    "/",
    response_model=list[WorkoutRead],
    summary="Get workouts with optional filters and pagination",
)

def list_workouts(
    name: str | None = Query(default=None, description="Filter workouts by name"),
    page: int = Query(default=1, ge=1, description="Page number, 10 workouts per page"),
    v: Literal["1", "2"] = Query(default="1", description="API version (query-parameter versioning)"),
    db: Session = Depends(get_db),
) -> list[Workout]:
    """Return one page of workouts ordered by name.

    Combine `name` to filter the results.
    """
    match v:
        case "1":
            return get_workouts_v1(db, name, page)

@router.post(
    "/",
    response_model=WorkoutRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new workout",
)

def create_workout(
    workout: WorkoutCreate,
    db: Session = Depends(get_db),
) -> Workout:
    """Create a new workout."""
    db_workout = Workout(**workout.model_dump())
    db.add(db_workout)
    db.commit()
    db.refresh(db_workout)
    return db_workout

@router.put(
    "/{workout_id}",
    response_model=WorkoutRead,
    summary="Update an existing workout",
    responses={404: {"description": "Workout not found"}},
)

def update_workout(
    workout_id: int,
    workout: WorkoutUpdate,
    db: Session = Depends(get_db),
) -> Workout:
    """Update an existing workout."""
    db_workout = db.query(Workout).filter(Workout.id == workout_id).first()
    if not db_workout:
        raise HTTPException(status_code=404, detail="Workout not found")
    for key, value in workout.model_dump().items():
        setattr(db_workout, key, value)
    db.commit()
    db.refresh(db_workout)
    return db_workout

@router.delete(
    "/{workout_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a workout",
    responses={404: {"description": "Workout not found"}},
)
def delete_workout(workout_id: int, db: Session = Depends(get_db),
) -> Response:
    """Delete a workout."""
    db_workout = db.query(Workout).filter(Workout.id == workout_id).first()
    if not db_workout:
        raise HTTPException(status_code=404, detail="Workout not found")
    db.delete(db_workout)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)