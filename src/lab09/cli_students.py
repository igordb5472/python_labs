import argparse
import sys

from src.lab08.models import make_student, format_student
from src.lab09.group import (
    ensure_storage,
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student,
)

DEFAULT_DB = "data/lab09/students.csv"


def print_student(student):
    """Вывести студента через format_student из ЛР8."""
    print(format_student(student))


def build_parser():
    parser = argparse.ArgumentParser(prog="cli_students")
    parser.add_argument(
        "--db",
        default=DEFAULT_DB,
        help=f"путь к CSV-хранилищу (по умолчанию {DEFAULT_DB})",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    def add_db_option(p):
        p.add_argument(
            "--db",
            default=argparse.SUPPRESS,
            help=f"путь к CSV-хранилищу (по умолчанию {DEFAULT_DB})",
        )

    p_add = sub.add_parser("add", help="добавить студента")
    add_db_option(p_add)
    p_add.add_argument("--fio", required=True)
    p_add.add_argument("--birthdate", required=True)
    p_add.add_argument("--group", required=True)
    p_add.add_argument("--gpa", required=True)

    p_list = sub.add_parser("list", help="вывести студентов")
    add_db_option(p_list)
    p_list.add_argument("--sort", choices=["fio", "gpa"], default=None)

    p_find = sub.add_parser("find", help="найти по подстроке в ФИО")
    add_db_option(p_find)
    p_find.add_argument("--q", required=True)

    p_remove = sub.add_parser("remove", help="удалить по ФИО")
    add_db_option(p_remove)
    p_remove.add_argument("--fio", required=True)

    p_update = sub.add_parser("update", help="обновить студента")
    add_db_option(p_update)
    p_update.add_argument("--fio", required=True)
    p_update.add_argument("--gpa")
    p_update.add_argument("--group")
    p_update.add_argument("--birthdate")

    return parser


if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()

    db = args.db

    ensure_storage(db)

    match args.command:
        case "add":
            gpa = float(args.gpa)
            student = make_student(
                args.fio,
                args.birthdate,
                args.group,
                gpa,
            )
            add_student(db, student)

        case "list":
            for student in list_students(db, sort_by=args.sort):
                print_student(student)

        case "find":
            for student in find_students(db, args.q):
                print_student(student)

        case "remove":
            removed = remove_student(db, args.fio)
            print(f"Удалено: {removed}")

        case "update":
            fields = {}

            if args.gpa is not None:
                fields["gpa"] = float(args.gpa)

            if args.group is not None:
                fields["group"] = args.group

            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if not fields:
                print("Не заданы поля для обновления", file=sys.stderr)

            ok = update_student(db, args.fio, **fields)
            if not ok:
                print(f"Студент не найден: {args.fio}", file=sys.stderr)