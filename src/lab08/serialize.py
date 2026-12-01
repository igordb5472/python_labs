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