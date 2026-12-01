## ЛР8 – Модель данных без классов: запись Student как словарь, валидация и сериализация

### Задание 1

Код lab08/models.py:
```python
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def make_student(fio, birthdate, group, gpa) -> dict:
    student = {"fio": " ".join(fio.split()), "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(student)
    student["gpa"] = float(gpa)
    return student

def validate_student(rec) -> None:
    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("rec must consists of STUDENT_FIELDS")
    if type(rec["fio"]) != str or len(rec["fio"]) == 0:
        raise ValueError("rec must have non-empty field fio")
    if type(rec["birthdate"]) != str:
        raise ValueError("rec must have field birthdate in ISO date format")
    try:
        if date.fromisoformat(rec["birthdate"]) > date.today():
            raise ValueError("rec birthdate must not be in the future")
    except:
        raise ValueError("rec must have birthdate field in ISO date format")
    if type(rec["group"]) != str or len(rec["group"]) == 0:
        raise ValueError("rec must have non-empty field group")
    if type(rec["gpa"]) not in (int, float) or not 0 <= rec["gpa"] <= 5:
        raise ValueError("rec must have float field gpa (0 <= gpa <= 5)")

def student_age(rec, today=None) -> int:
    validate_student(rec)
    birthdate = date.fromisoformat(rec["birthdate"])
    if today == None:
        today_date = date.today()
        today = date.isoformat(today_date)
    try:
        if date.fromisoformat(today) > date.today():
            raise ValueError("today must not be in the future")
    except:
        raise ValueError("today must be in ISO date format")
    return today_date.year - birthdate.year - ((today_date.month, today_date.day) < (birthdate.month, birthdate.day))

def format_student(rec) -> str:
    validate_student(rec)
    print(f"{rec["fio"]} ({rec["group"]}), {student_age(rec["birthdate"])} лет, GPA {rec["gpa"]:.2f}")

def student_to_dict(rec) -> dict:
    return make_student(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])

def student_from_dict(d) -> dict:
    if "fio" not in d or "birthdate" not in d or "group" not in d or "gpa" not in d:
        return ValueError("d must have all of STUDENT_FIELDS")
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])
        
```


### Задание 2

Код lab08/serialize.py:
```python
import json
from src.lab08.models import student_to_dict, student_from_dict

def students_to_json(students, path):
    data = [student_to_dict(s) for s in students]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def students_from_json(path) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [student_from_dict(item) for item in data]

if __name__ == "__main__":
    students = students_from_json("data/lab08/students_input.json")
    students_to_json(students=students, path="data/lab08/students_output.json")
    try:
        students_from_json("data/lab08/students_bad.json")
        print("TESTS FAILED: bad JSON passed")
    except:
        print("TESTS PASSED")
```

### Тесты

Запуск serialize.py:
![](../../images/lab08/tests.png)