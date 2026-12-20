from sqlalchemy import desc, func

from db import SessionLocal
from models import Grade, Group, Student, Subject, Teacher


def select_1():
    with SessionLocal() as session:
        return (
            session.query(
                Student.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade"),
            )
            .select_from(Grade)
            .join(Student)
            .group_by(Student.id)
            .order_by(desc("avg_grade"))
            .limit(5)
            .all()
        )


def select_2(subject_name):
    with SessionLocal() as session:
        return (
            session.query(
                Student.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade"),
            )
            .select_from(Grade)
            .join(Student)
            .join(Subject)
            .filter(Subject.name == subject_name)
            .group_by(Student.id)
            .order_by(desc("avg_grade"))
            .first()
        )


def select_3(subject_name):
    with SessionLocal() as session:
        return (
            session.query(
                Group.name,
                func.round(func.avg(Grade.grade), 2).label("avg_grade"),
            )
            .select_from(Grade)
            .join(Student)
            .join(Group)
            .join(Subject)
            .filter(Subject.name == subject_name)
            .group_by(Group.id)
            .all()
        )


def select_4():
    with SessionLocal() as session:
        return session.query(func.round(func.avg(Grade.grade), 2)).scalar()


def select_5(teacher_name):
    with SessionLocal() as session:
        return (
            session.query(Subject.name)
            .join(Teacher)
            .filter(Teacher.fullname == teacher_name)
            .all()
        )


def select_6(group_name):
    with SessionLocal() as session:
        return (
            session.query(Student.fullname)
            .join(Group)
            .filter(Group.name == group_name)
            .all()
        )


def select_7(group_name, subject_name):
    with SessionLocal() as session:
        return (
            session.query(Student.fullname, Grade.grade, Grade.date)
            .select_from(Grade)
            .join(Student)
            .join(Group)
            .join(Subject)
            .filter(Group.name == group_name, Subject.name == subject_name)
            .all()
        )


def select_8(teacher_name):
    with SessionLocal() as session:
        return (
            session.query(func.round(func.avg(Grade.grade), 2))
            .select_from(Grade)
            .join(Subject)
            .join(Teacher)
            .filter(Teacher.fullname == teacher_name)
            .scalar()
        )


def select_9(student_name):
    with SessionLocal() as session:
        return (
            session.query(Subject.name)
            .select_from(Grade)
            .join(Subject)
            .join(Student)
            .filter(Student.fullname == student_name)
            .distinct()
            .all()
        )


def select_10(student_name, teacher_name):
    with SessionLocal() as session:
        return (
            session.query(Subject.name)
            .select_from(Grade)
            .join(Subject)
            .join(Student)
            .join(Teacher)
            .filter(
                Student.fullname == student_name,
                Teacher.fullname == teacher_name,
            )
            .distinct()
            .all()
        )


def select_11(teacher_name, student_name):
    with SessionLocal() as session:
        return (
            session.query(func.round(func.avg(Grade.grade), 2))
            .select_from(Grade)
            .join(Subject)
            .join(Teacher)
            .join(Student)
            .filter(
                Teacher.fullname == teacher_name,
                Student.fullname == student_name,
            )
            .scalar()
        )


def select_12(group_name, subject_name):
    with SessionLocal() as session:
        last_date = (
            session.query(func.max(Grade.date))
            .select_from(Grade)
            .join(Student)
            .join(Group)
            .join(Subject)
            .filter(Group.name == group_name, Subject.name == subject_name)
            .scalar_subquery()
        )
        return (
            session.query(Student.fullname, Grade.grade, Grade.date)
            .select_from(Grade)
            .join(Student)
            .join(Group)
            .join(Subject)
            .filter(
                Group.name == group_name,
                Subject.name == subject_name,
                Grade.date == last_date,
            )
            .all()
        )


if __name__ == "__main__":
    with SessionLocal() as session:
        subject = session.query(Subject.name).first()
        teacher = session.query(Teacher.fullname).first()
        group = session.query(Group.name).first()
        student = session.query(Student.fullname).first()

    subject_name = subject[0] if subject else None
    teacher_name = teacher[0] if teacher else None
    group_name = group[0] if group else None
    student_name = student[0] if student else None

    print("select_1:", select_1())
    print("select_2:", select_2(subject_name))
    print("select_3:", select_3(subject_name))
    print("select_4:", select_4())
    print("select_5:", select_5(teacher_name))
    print("select_6:", select_6(group_name))
    print("select_7:", select_7(group_name, subject_name)[:5])
    print("select_8:", select_8(teacher_name))
    print("select_9:", select_9(student_name))
    print("select_10:", select_10(student_name, teacher_name))
    print("select_11:", select_11(teacher_name, student_name))
    print("select_12:", select_12(group_name, subject_name))
