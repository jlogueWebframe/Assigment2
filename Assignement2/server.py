# for creating the WebAPI application
from fastapi import FastAPI

# one router per API version
from routers.v1 import exercises as exercises_v1
from routers.v1 import superset as superset_v1
from routers.v1 import workouts as workouts_v1


# Tag descriptions group the endpoints and are shown in Swagger UI and ReDoc
tags_metadata = [
    {"name": "Exercises v1", "description": "Version 1 of the exercise endpoints."},

]

# Declare the app object
# Swagger UI is served at /docs, ReDoc at /redoc, and the raw OpenAPI document at /openapi.json
app = FastAPI(
    title="Workout Management API",
    summary="Demo API for managing workouts",
    description=(
        "Demo API for buliding workouts, backed by PostgreSQL.\n\n"
        "Descriptions support **Markdown**. "
        "All endpoints require HTTP Basic authentication."
    ),
    version="4.0.0",
    contact={"name": "COMP3033 Web Frameworks and APIs"},
    openapi_tags=tags_metadata,
)

# The original URL keeps working and serves v1; it is hidden from the docs because /api/v1/exercises documents the same routes
app.include_router(exercises_v1.router, prefix="/api/exercises", include_in_schema=False)
app.include_router(exercises_v1.router, prefix="/api/v1/exercises")
app.include_router(superset_v1.router, prefix="/api/supersets", include_in_schema=False)
app.include_router(superset_v1.router, prefix="/api/v1/supersets")
app.include_router(workouts_v1.router, prefix="/api/v1/workouts")
app.include_router(workouts_v1.router, prefix="/api/workouts", include_in_schema=False) 