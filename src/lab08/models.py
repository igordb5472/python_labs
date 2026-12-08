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
    try:
        gpa = float(rec["gpa"])
        if not 0 <= gpa <= 5:
            raise ValueError("rec gpa must be in range [0, 5]")
    except:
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
    return f"{rec["fio"]} ({rec["group"]}), {student_age(rec)} лет, GPA {rec["gpa"]:.2f}"

def student_to_dict(rec) -> dict:
    return make_student(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])

def student_from_dict(d) -> dict:
    if "fio" not in d or "birthdate" not in d or "group" not in d or "gpa" not in d:
        raise ValueError("d must have all of STUDENT_FIELDS")
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])
        