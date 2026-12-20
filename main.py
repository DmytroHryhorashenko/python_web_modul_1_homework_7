import argparse
from datetime import datetime

from db import SessionLocal
from models import Grade, Group, Student, Subject, Teacher


MODELS = {
    "Teacher": Teacher,
    "Group": Group,
    "Student": Student,
    "Subject": Subject,
    "Grade": Grade,
}


def parse_date(value):
    if value is None:
        return datetime.now().date()
    return datetime.strptime(value, "%Y-%m-%d").date()


def format_obj(obj):
    if isinstance(obj, Teacher):
        return f"Teacher(id={obj.id}, fullname={obj.fullname!r})"
    if isinstance(obj, Group):
        return f"Group(id={obj.id}, name={obj.name!r})"
    if isinstance(obj, Student):
        return f"Student(id={obj.id}, fullname={obj.fullname!r}, group_id={obj.group_id})"
    if isinstance(obj, Subject):
        return f"Subject(id={obj.id}, name={obj.name!r}, teacher_id={obj.teacher_id})"
    if isinstance(obj, Grade):
        return (
            f"Grade(id={obj.id}, student_id={obj.student_id}, "
            f"subject_id={obj.subject_id}, grade={obj.grade}, date={obj.date})"
        )
    return str(obj)


def create(session, model, args):
    if model is Teacher:
        obj = Teacher(fullname=args.name)
    elif model is Group:
        obj = Group(name=args.name)
    elif model is Student:
        obj = Student(fullname=args.name, group_id=args.group_id)
    elif model is Subject:
        obj = Subject(name=args.name, teacher_id=args.teacher_id)
    elif model is Grade:
        obj = Grade(
            student_id=args.student_id,
            subject_id=args.subject_id,
            grade=args.grade,
            date=parse_date(args.date),
        )
    else:
        raise ValueError(f"Unsupported model: {model}")

    session.add(obj)
    session.commit()
    print("created:", format_obj(obj))


def list_items(session, model):
    items = session.query(model).all()
    if not items:
        print("empty")
        return
    for item in items:
        print(format_obj(item))


def update(session, model, args):
    obj = session.query(model).filter_by(id=args.id).first()
    if obj is None:
        print(f"{model.__name__} with id={args.id} not found")
        return

    if model is Teacher and args.name:
        obj.fullname = args.name
    elif model is Group and args.name:
        obj.name = args.name
    elif model is Student:
        if args.name:
            obj.fullname = args.name
        if args.group_id is not None:
            obj.group_id = args.group_id
    elif model is Subject:
        if args.name:
            obj.name = args.name
        if args.teacher_id is not None:
            obj.teacher_id = args.teacher_id
    elif model is Grade:
        if args.student_id is not None:
            obj.student_id = args.student_id
        if args.subject_id is not None:
            obj.subject_id = args.subject_id
        if args.grade is not None:
            obj.grade = args.grade
        if args.date is not None:
            obj.date = parse_date(args.date)

    session.commit()
    print("updated:", format_obj(obj))


def remove(session, model, args):
    obj = session.query(model).filter_by(id=args.id).first()
    if obj is None:
        print(f"{model.__name__} with id={args.id} not found")
        return
    session.delete(obj)
    session.commit()
    print("removed:", format_obj(obj))


def main():
    parser = argparse.ArgumentParser(description="CRUD CLI for university database")
    parser.add_argument("-a", "--action", required=True, choices=["create", "list", "update", "remove"])
    parser.add_argument("-m", "--model", required=True, choices=list(MODELS))
    parser.add_argument("-n", "--name")
    parser.add_argument("--id", type=int)
    parser.add_argument("--group_id", type=int)
    parser.add_argument("--teacher_id", type=int)
    parser.add_argument("--student_id", type=int)
    parser.add_argument("--subject_id", type=int)
    parser.add_argument("--grade", type=int)
    parser.add_argument("--date", help="Grade date in YYYY-MM-DD format")
    args = parser.parse_args()

    model = MODELS[args.model]
    session = SessionLocal()
    try:
        if args.action == "create":
            create(session, model, args)
        elif args.action == "list":
            list_items(session, model)
        elif args.action == "update":
            update(session, model, args)
        elif args.action == "remove":
            remove(session, model, args)
    finally:
        session.close()


if __name__ == "__main__":
    main()
