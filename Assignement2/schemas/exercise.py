"""Pydantic response schema for the Project entity.

This is intentionally separate from the SQLAlchemy model class in
db/models.py. The ORM model describes the database table; this schema
describes the shape of the HTTP response body.
"""
from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


MuscleGroups = Literal["Core", "Push", "Pull", "Hinge"]

class ExerciseBase(BaseModel):
    # description and examples are copied into the OpenAPI schema and Swagger UI
    name: str = Field(
        min_length=1,
        max_length=100,
        description="Workout name",
        examples=["Bispect Curls"],
    )
    repetitions: int = Field(description="Repetitions", examples=[10])
    sets: int = Field(description="Sets", examples=[3]) 
    weight: str = Field(description="Weight", examples=["20kg"])
    muscleGroup: MuscleGroups = Field(description="Muscle group")
  

class ExerciseCreate(ExerciseBase):
    """Validates the body of POST /api/exercises/."""

class ExerciseUpdate(ExerciseBase):
    """Validates the complete replacement body of PUT /api/exercises/{id}."""

class ExerciseRead(ExerciseBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
