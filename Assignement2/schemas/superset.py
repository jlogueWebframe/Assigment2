"""Pydantic response schema for the Project entity.

This is intentionally separate from the SQLAlchemy model class in
db/models.py. The ORM model describes the database table; this schema
describes the shape of the HTTP response body.
"""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

class SupersetBase(BaseModel):
    # description and examples are copied into the OpenAPI schema and Swagger UI
    name: str = Field(
        min_length=1,
        max_length=100,
        description="Superset name",
        examples=["Bispect Curls and Lunges"],
    )
    description: str = Field(description="Description", examples=["This is a superset."])
    exercise1: list[int] = Field(description="List of exercise IDs", examples=[[1, 2]])


class SupersetCreate(SupersetBase):
    """Validates the body of POST /api/supersets/."""


class SupersetUpdate(SupersetBase):
    """Validates the complete replacement body of PUT /api/supersets/{id}."""


class SupersetRead(SupersetBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


SuperSetCreate = SupersetCreate