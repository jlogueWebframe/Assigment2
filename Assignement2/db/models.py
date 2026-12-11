"""SQLAlchemy mapped model classes (code-first ORM models).

These classes describe the database tables. Alembic compares them against
the live database schema to autogenerate migrations.
"""
from datetime import date, datetime

from sqlalchemy import Integer, func
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

from db.connection import Base



class User(Base):
    """Maps to the 'users' table created by the Alembic migrations."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(nullable=False, unique=True)
    email: Mapped[str] = mapped_column(nullable=False, unique=True)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(), onupdate=func.now()
    )

class Exercise(Base):
    """Maps to the 'exercises' table created by the Alembic migrations."""

    __tablename__ = "exercises"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    repetitions: Mapped[int] = mapped_column(nullable=False)
    sets: Mapped[int] = mapped_column(nullable=False)
    weight: Mapped[str] = mapped_column
    muscleGroup: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(), onupdate=func.now()
    )

class superSet(Base):
    """Maps to the 'superSets' table created by the Alembic migrations."""

    __tablename__ = "superSets"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    exercise1: Mapped[int] = mapped_column(nullable=False)
    exercise2: Mapped[int] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(), onupdate=func.now()
    )

class Workout(Base):
    """Maps to the 'workouts' table created by the Alembic migrations."""

    __tablename__ = "workouts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    superSetIDs: Mapped[list[int]] = mapped_column(ARRAY(Integer),nullable=False,default=list,)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(), onupdate=func.now()
    )