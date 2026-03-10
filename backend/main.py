from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from sqlmodel import select, func
import io, csv

try:
    from .models import Student, Class
    from .db import init_db, get_session
except Exception:
    from models import Student, Class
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
def list_students(search: str | None = None):
    with get_session() as session:
        q = select(Student)
        if search:
            q = select(Student).where(Student.name.ilike(f"%{search}%"))
        return session.exec(q).all()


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
        for k, v in student.dict().items():
            setattr(existing, k, v)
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


@app.post("/classes")
def add_class(cls: Class):
    with get_session() as session:
        session.add(cls)
        session.commit()
        session.refresh(cls)
        return cls


@app.get("/classes")
def list_classes():
    with get_session() as session:
        return session.exec(select(Class)).all()


@app.get("/stats")
def stats():
    with get_session() as session:
        total = session.exec(select(func.count()).select_from(Student)).one()
        avg = session.exec(select(func.avg(Student.gpa))).one()
        majors = session.exec(select(Student.major, func.count()).group_by(Student.major)).all()
        return {"total": total, "avg_gpa": avg, "by_major": {m: c for m, c in majors}}


@app.get("/students/export")
def export_csv():
    with get_session() as session:
        rows = session.exec(select(Student)).all()
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["student_id","name","birth_year","major","gpa","class_id"])
        for r in rows:
            writer.writerow([r.student_id, r.name, r.birth_year, r.major, r.gpa, r.class_id])
        output.seek(0)
        return StreamingResponse(io.BytesIO(output.getvalue().encode()), media_type='text/csv', headers={"Content-Disposition":"attachment; filename=students.csv"})
