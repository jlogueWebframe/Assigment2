"""Pydantic schemas package.

Each module groups the response schemas for one entity, the same way
db/models.py groups SQLAlchemy mapped classes. Schemas are re-exported here
so callers can keep writing `from schemas import ProjectRead` instead of
reaching into submodules.
"""
from schemas.exercise import (
    ExerciseBase,
    ExerciseCreate,
    ExerciseRead,
    ExerciseUpdate,
    MuscleGroups,
)
from schemas.superset import (
    SuperSetCreate,
    SupersetBase,
    SupersetCreate,
    SupersetRead,
    SupersetUpdate,
)
from schemas.workouts import (
    WorkoutBase,
    WorkoutCreate,
    WorkoutRead,
    WorkoutUpdate
)

__all__ = [
    "ExerciseBase",
    "ExerciseCreate",
    "ExerciseRead",
    "ExerciseUpdate",
    "MuscleGroups",
    "SuperSetCreate",
    "SupersetBase",
    "SupersetCreate",
    "SupersetRead",
    "SupersetUpdate",
    "WorkoutBase",
    "WorkoutCreate",
    "WorkoutRead",
    "WorkoutUpdate",
]
