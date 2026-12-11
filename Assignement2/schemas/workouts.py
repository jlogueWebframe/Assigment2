"""Pydantic response schema for the Project entity.

This is intentionally separate from the SQLAlchemy model class in
db/models.py. The ORM model describes the database table; this schema
describes the shape of the HTTP response body.
"""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

class WorkoutBase(BaseModel):
    # description and examples are copied into the OpenAPI schema and Swagger UI
    name: str = Field(
        min_length=1,
        max_length=100,
        description="Workout name",
        examples=["Leg Day"],
    )
    description: str = Field(description="Description", examples=["This is a workout."])
    exercises: list[int] = Field(description="List of superset IDs", examples=[[1, 2]])

class WorkoutCreate(WorkoutBase):
    """Validates the body of POST /api/workouts/."""    

class WorkoutUpdate(WorkoutBase):
    """Validates the complete replacement body of PUT /api/workouts/{id}."""    

class WorkoutRead(WorkoutBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime