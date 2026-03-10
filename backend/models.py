from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional


class Class(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    class_id: str
    class_name: str
    advisor: str
    students: List["Student"] = Relationship(back_populates="class_")


class Student(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    student_id: str
    name: str
    birth_year: int
    major: str
    gpa: float
    class_id: Optional[int] = Field(default=None, foreign_key="class.id")
    class_: Optional[Class] = Relationship(back_populates="students")
