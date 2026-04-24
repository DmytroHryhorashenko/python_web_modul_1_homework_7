from sqlalchemy import func, desc
from db import SessionLocal
from models import Student, Teacher, Subject, Group, Grade


def select_1():
    session = SessionLocal()
    return session.query(
        Student.fullname,
        func.round(func.avg(Grade.grade), 2).label("avg")
    ).join(Grade).group_by(Student.id).order_by(desc("avg")).limit(5).all()


def select_2(subject_name):
    session = SessionLocal()
    return session.query(
        Student.fullname,
        func.avg(Grade.grade)
    ).join(Grade).join(Subject).filter(
        Subject.name == subject_name
    ).group_by(Student.id).order_by(desc(func.avg(Grade.grade))).first()


def select_3(subject_name):
    session = SessionLocal()
    return session.query(
        Group.name,
        func.avg(Grade.grade)
    ).join(Student).join(Grade).join(Subject).filter(
        Subject.name == subject_name
    ).group_by(Group.id).all()


def select_4():
    session = SessionLocal()
    return session.query(func.avg(Grade.grade)).scalar()


def select_5(teacher_name):
    session = SessionLocal()
    return session.query(Subject.name).join(Teacher).filter(
        Teacher.fullname == teacher_name
    ).all()


def select_6(group_name):
    session = SessionLocal()
    return session.query(Student.fullname).join(Group).filter(
        Group.name == group_name
    ).all()


def select_7(group_name, subject_name):
    session = SessionLocal()
    return session.query(Student.fullname, Grade.grade).join(Group).join(Grade).join(Subject).filter(
        Group.name == group_name,
        Subject.name == subject_name
    ).all()


def select_8(teacher_name):
    session = SessionLocal()
    return session.query(func.avg(Grade.grade)).join(Subject).join(Teacher).filter(
        Teacher.fullname == teacher_name
    ).scalar()


def select_9(student_name):
    session = SessionLocal()
    return session.query(Subject.name).join(Grade).join(Student).filter(
        Student.fullname == student_name
    ).all()


def select_10(student_name, teacher_name):
    session = SessionLocal()
    return session.query(Subject.name).join(Grade).join(Student).join(Teacher).filter(
        Student.fullname == student_name,
        Teacher.fullname == teacher_name
    ).all()