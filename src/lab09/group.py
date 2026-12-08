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