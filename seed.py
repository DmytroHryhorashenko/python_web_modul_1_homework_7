from datetime import datetime, timedelta
from random import choice, randint

from faker import Faker

from db import SessionLocal
from models import Grade, Group, Student, Subject, Teacher

fake = Faker()

SUBJECT_NAMES = [
    "Math",
    "Physics",
    "History",
    "Biology",
    "Chemistry",
    "English",
    "Programming",
]


def seed():
    session = SessionLocal()
    try:
        session.query(Grade).delete()
        session.query(Student).delete()
        session.query(Subject).delete()
        session.query(Teacher).delete()
        session.query(Group).delete()
        session.commit()

        groups = [Group(name=f"GR-{i}") for i in range(1, 4)]
        session.add_all(groups)

        teachers = [Teacher(fullname=fake.name()) for _ in range(4)]
        session.add_all(teachers)

        subjects = [
            Subject(name=name, teacher=teachers[i % len(teachers)])
            for i, name in enumerate(SUBJECT_NAMES)
        ]
        session.add_all(subjects)

        students = [
            Student(fullname=fake.name(), group=choice(groups))
            for _ in range(40)
        ]
        session.add_all(students)
        session.commit()

        for student in students:
            total_grades = randint(10, 20)
            for _ in range(total_grades):
                session.add(
                    Grade(
                        student=student,
                        subject=choice(subjects),
                        grade=randint(1, 12),
                        date=datetime.now().date() - timedelta(days=randint(0, 100)),
                    )
                )

        session.commit()
        print("Database seeded successfully")
    finally:
        session.close()


if __name__ == "__main__":
    seed()
