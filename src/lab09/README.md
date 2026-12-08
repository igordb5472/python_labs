## ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

### Задание 1

Код lab09/group.py:
```python
import csv
from pathlib import Path

from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student,
)

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    """Создать CSV-хранилище с заголовком, если его ещё нет."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.stat().st_size == 0:
        path.write_text(",".join(HEADER) + "\n", encoding="utf-8")


def load_students(path) -> list[dict]:
    """Прочитать всех студентов из CSV."""
    path = Path(path)

    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != list(HEADER):
            raise ValueError(
                f"Ожидался заголовок {','.join(HEADER)}, "
                f"получено: {reader.fieldnames}"
            )

        students = []
        for line_no, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"Строка {line_no}: лишние колонки")

            try:
                student = student_from_dict(row)
            except Exception as exc:
                raise ValueError(f"Строка {line_no}: {exc}") from exc

            if isinstance(student, Exception):
                raise ValueError(f"Строка {line_no}: {student}")

            students.append(student)

        return students


def save_students(path, students):
    """Перезаписать CSV целиком."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    """Добавить студента."""
    validate_student(student)
    ensure_storage(path)

    students = load_students(path)
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None) -> list[dict]:
    """Вернуть всех студентов, при необходимости отсортированных."""
    students = load_students(path)

    if sort_by is None:
        return students

    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])

    if sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])

    raise ValueError("sort_by должен быть None, 'fio' или 'gpa'")


def find_students(path, substr: str) -> list[dict]:
    """Найти студентов по подстроке в ФИО без учёта регистра."""
    q = substr.casefold()
    return [
        s for s in load_students(path)
        if q in s["fio"].casefold()
    ]


def remove_student(path, fio: str) -> int:
    """Удалить все записи с указанным ФИО. Вернуть число удалённых."""
    students = load_students(path)
    kept = [s for s in students if s["fio"] != fio]

    removed = len(students) - len(kept)
    if removed:
        save_students(path, kept)

    return removed


def update_student(path, fio: str, **fields) -> bool:
    """Обновить первую запись с указанным ФИО."""
    unknown = set(fields) - set(HEADER)
    if unknown:
        raise KeyError(
            f"неизвестные поля {sorted(unknown)}, "
            f"допустимые: {list(HEADER)}"
        )

    students = load_students(path)

    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated = dict(student)
            updated.update(fields)

            validate_student(updated)

            students[i] = updated
            save_students(path, students)
            return True

    return False
```


### Задание 2

Код lab09/cli_students.py:
```python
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
```

### Тесты

#### Добавление:
![](../../images/lab09/add.png)

#### Вывод:
![](../../images/lab09/print.png)

#### Вывод (отсортированный):
![](../../images/lab09/print_sorted.png)

#### Поиск:
![](../../images/lab09/search.png)

#### Обновление:
![](../../images/lab09/update.png)

#### Удаление:
![](../../images/lab09/delete.png)