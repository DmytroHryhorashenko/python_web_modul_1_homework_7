from faker import Faker
from random import randint, choice
from datetime import datetime, timedelta

from db import engine, SessionLocal
from models import Base, Group, Student, Teacher, Subject, Grade

fake = Faker()

Base.metadata.create_all(bind=engine)

session = SessionLocal()

# GROUPS
groups = [Group(name=f"GR-{i}") for i in range(1, 4)]
session.add_all(groups)

# TEACHERS
teachers = [Teacher(fullname=fake.name()) for _ in range(4)]
session.add_all(teachers)

# SUBJECTS
subjects = [
    Subject(name="Math", teacher=teachers[0]),
    Subject(name="Physics", teacher=teachers[1]),
    Subject(name="History", teacher=teachers[2]),
    Subject(name="Biology", teacher=teachers[3]),
]
session.add_all(subjects)

# STUDENTS
students = []
for _ in range(40):
    students.append(
        Student(
            fullname=fake.name(),
            group=choice(groups)
        )
    )

session.add_all(students)
session.commit()

# GRADES
for student in students:
    for subject in subjects:
        for _ in range(randint(5, 10)):
            grade = Grade(
                student=student,
                subject=subject,
                grade=randint(1, 12),
                date=datetime.now() - timedelta(days=randint(0, 100))
            )
            session.add(grade)

session.commit()
session.close()

print("Database seeded successfully")