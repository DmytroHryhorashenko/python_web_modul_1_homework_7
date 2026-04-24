import argparse
from db import session
from models import Student, Teacher, Group


parser = argparse.ArgumentParser()
parser.add_argument("-a", "--action")
parser.add_argument("-m", "--model")
parser.add_argument("--name")
parser.add_argument("--id")

args = parser.parse_args()


models = {
    "Student": Student,
    "Teacher": Teacher,
    "Group": Group
}

Model = models.get(args.model)


if args.action == "create":
    obj = Model(name=args.name)
    session.add(obj)
    session.commit()
    print("created")

elif args.action == "list":
    print(session.query(Model).all())

elif args.action == "update":
    obj = session.query(Model).filter_by(id=args.id).first()
    obj.name = args.name
    session.commit()

elif args.action == "remove":
    obj = session.query(Model).filter_by(id=args.id).first()
    session.delete(obj)
    session.commit()