try:
    from .db import init_db, get_session
    from .models import Student
except Exception:
    from db import init_db, get_session
    from models import Student


def seed():
    init_db()
    students = [
        Student(student_id="S001", name="Nguyen Van A", birth_year=2000, major="CS", gpa=3.4),
        Student(student_id="S002", name="Tran Thi B", birth_year=1999, major="Math", gpa=3.7),
        Student(student_id="S003", name="Le Van C", birth_year=2001, major="CS", gpa=3.1),
    ]
    with get_session() as s:
        for st in students:
            s.add(st)
        s.commit()


if __name__ == "__main__":
    seed()
    print("Seeded sample data to part1_backend.db")
