try:
    from .db import init_db, get_session
    from .models import Student, Class
except Exception:
    from db import init_db, get_session
    from models import Student, Class


def seed():
    init_db()
    classes = [
        Class(class_id='C01', class_name='Computer Science 1', advisor='Nguyen Van A'),
    ]
    students = [
        Student(student_id='S101', name='Pham Thi X', birth_year=2000, major='CS', gpa=3.5, class_id=1),
        Student(student_id='S102', name='Hoang Van Y', birth_year=1999, major='Math', gpa=3.8, class_id=1),
    ]
    with get_session() as s:
        for c in classes:
            s.add(c)
        s.commit()
        for st in students:
            s.add(st)
        s.commit()


if __name__ == '__main__':
    seed()
    print('Seeded part2_backend.db')
