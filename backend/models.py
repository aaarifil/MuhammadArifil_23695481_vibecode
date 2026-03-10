from sqlmodel import SQLModel, Field


class Student(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    student_id: str
    name: str
    birth_year: int
    major: str
    gpa: float
