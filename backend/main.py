from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import select

try:
    from .models import Student
    from .db import init_db, get_session
except Exception:
    from models import Student
    from db import init_db, get_session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/students")
def list_students():
    with get_session() as session:
        students = session.exec(select(Student)).all()
        return students


@app.post("/students")
def add_student(student: Student):
    with get_session() as session:
        session.add(student)
        session.commit()
        session.refresh(student)
        return student


@app.put("/students/{student_id}")
def edit_student(student_id: int, student: Student):
    with get_session() as session:
        existing = session.get(Student, student_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Not found")
        existing.student_id = student.student_id
        existing.name = student.name
        existing.birth_year = student.birth_year
        existing.major = student.major
        existing.gpa = student.gpa
        session.add(existing)
        session.commit()
        session.refresh(existing)
        return existing


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with get_session() as session:
        existing = session.get(Student, student_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Not found")
        session.delete(existing)
        session.commit()
        return {"ok": True}
