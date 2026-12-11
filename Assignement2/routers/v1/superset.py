# Handles /api/v1/supersets (and the legacy /api/supersets alias)
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from db.connection import get_db
from db.models import User, Exercise, superSet, Workout
from schemas import SupersetCreate, SupersetRead, SupersetUpdate
from security import require_basic_auth

router = APIRouter(
    tags=["Supersets v1"],
    dependencies=[Depends(require_basic_auth)],
    responses={401: {"description": "Missing or invalid Basic credentials"}},
)

def get_supersets_v1(
    db: Session, name: str | None, page: int
) -> list[superSet]:
    page_size = 10
    query = db.query(superSet)

    if name is not None:
        query = query.filter(superSet.name.ilike(f"%{name}%"))

    # ID is a tie-breaker so pages are stable when names match
    return (
        query.order_by(superSet.name.asc(), superSet.id.asc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

@router.get(
    "/",
    response_model=list[SupersetRead],
    summary="Get supersets with optional filters and pagination",
)
def list_supersets(
    name: str | None = Query(default=None, description="Filter supersets by name"),
    exercise1: list[int] | None = Query(default=None, description="Filter supersets by exercise IDs"),
    page: int = Query(default=1, ge=1, description="Page number, 10 supersets per page"),
    v: Literal["1", "2"] = Query(default="1", description="API version (query-parameter versioning)"),
    db: Session = Depends(get_db),
) -> list[superSet]:
    """Return one page of supersets ordered by name.

    Combine `name` to filter the results.
    """
    match v:
        case "1":
            return get_supersets_v1(db, name, page)


@router.post(
    "/",    
    response_model=SupersetRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new superset",
)

def create_superset(
    superset: SupersetCreate,
    db: Session = Depends(get_db),
) -> superSet:
    """Create a new superset with the provided data."""
    new_superset = superSet(
        name=superset.name,
        description=superset.description,
        exercise1=superset.exercise1[0] if len(superset.exercise1) > 0 else None,
        exercise2=superset.exercise1[1] if len(superset.exercise1) > 1 else None,
    )
    db.add(new_superset)
    db.commit()
    db.refresh(new_superset)
    return new_superset

@router.put(
    "/{superset_id}",
    response_model=SupersetRead,
    summary="Update an existing superset",
)
def update_superset(
    superset_id: int,
    superset: SupersetUpdate,
    db: Session = Depends(get_db),
) -> superSet:
    """Update an existing superset with the provided data."""
    db_superset = db.query(superSet).filter(superSet.id == superset_id).first()
    if not db_superset:
        raise HTTPException(status_code=404, detail="Superset not found")

    for key, value in superset.model_dump(exclude_unset=True).items():
        setattr(db_superset, key, value)

    db.commit()
    db.refresh(db_superset)
    return db_superset

@router.delete(
    "/{superset_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a superset",
    responses={404: {"description": "Superset not found"}},
)
def delete_superset(superset_id: int,
    db: Session = Depends(get_db),
) -> Response:
    """Delete a superset by ID."""
    db_superset = db.query(superSet).filter(superSet.id == superset_id).first()
    if not db_superset:
        raise HTTPException(status_code=404, detail="Superset not found")

    db.delete(db_superset)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
