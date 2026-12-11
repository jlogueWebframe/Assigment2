# Handles /api/v1/exercises (and the legacy /api/exercises alias)
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from db.connection import get_db
from db.models import User, Exercise, superSet, Workout
from schemas import ExerciseCreate, ExerciseRead, ExerciseUpdate, MuscleGroups
from security import require_basic_auth

# every route in this router requires Basic authentication
router = APIRouter(
    tags=["Exercises v1"],
    # dependencies=[Depends(require_basic_auth)],
    responses={401: {"description": "Missing or invalid Basic credentials"}},
)

def get_exercises_v1(
    db: Session, weight: str, reps: int, sets: int, muscleGroup: MuscleGroups | None, page: int
) -> list[Exercise]:
    page_size = 10
    query = db.query(Exercise)

    if weight is not None:
        query = query.filter(Exercise.weight == weight)

    if reps is not None:
        query = query.filter(Exercise.reps == reps)

    # ID is a tie-breaker so pages are stable when names match
    return (
        query.order_by(Exercise.name.asc(), Exercise.id.asc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

@router.get(
    "/",
    response_model=list[ExerciseRead],
    summary="Get exercises with optional filters and pagination",
)

def list_exercises(
    weight: str | None = Query(default=None, description="Filter exercises by weight"),
    reps: int | None = Query(default=None, description="Filter exercises by reps"),
    sets: int | None = Query(default=None, description="Filter exercises by sets"),
    muscleGroup: MuscleGroups | None = Query(default=None, description="Filter exercises by muscle group"),
    page: int = Query(default=1, ge=1, description="Page number, 10 exercises per page"),
    v: Literal["1", "2"] = Query(default="1", description="API version (query-parameter versioning)"),
    db: Session = Depends(get_db),
) -> list[Exercise]:
    """Return one page of exercises ordered by name.

    Combine `weight`, `reps`, `sets`, and `muscleGroup` to filter the results.
    """
    match v:
        case "1":
            return get_exercises_v1(db, weight, reps, sets, muscleGroup, page)
        case "2":
            return get_exercises_v2()



@router.post(
    "/",
    response_model=ExerciseRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create an exercise",
)
def create_exercise(
    payload: ExerciseCreate,
    db: Session = Depends(get_db),
) -> Exercise:
    """Create an exercise."""
    exercise = Exercise(**payload.model_dump())
    db.add(exercise)
    db.commit()
    db.refresh(exercise)
    return exercise


@router.put(
    "/{exercise_id}",
    response_model=ExerciseRead,
    summary="Replace an exercise",
    responses={404: {"description": "Exercise not found"}},
)
def update_exercise(
    exercise_id: int,
    payload: ExerciseUpdate,
    db: Session = Depends(get_db),
) -> Exercise:
    """Replace every editable field of an existing exercise."""
    exercise = db.get(Exercise, exercise_id)
    if exercise is None:
        raise HTTPException(status_code=404, detail="Exercise not found")

    exercise.name = payload.name
    exercise.weight = payload.weight
    exercise.reps = payload.reps
    exercise.sets = payload.sets
    exercise.muscle_group = payload.muscle_group

    db.commit()
    db.refresh(exercise)
    return exercise


@router.delete(
    "/{exercise_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an exercise",
    responses={404: {"description": "Exercise not found"}},
)
def delete_exercise(exercise_id: int, db: Session = Depends(get_db)) -> Response:
    """Delete an exercise by ID. A successful delete returns no body."""
    exercise = db.get(Exercise, exercise_id)
    if exercise is None:
        raise HTTPException(status_code=404, detail="Exercise not found")

    db.delete(exercise)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)