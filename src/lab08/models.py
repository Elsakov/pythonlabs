"""Модель данных Student: запись-словарь, валидация и функции."""
from datetime import date
from typing import Optional

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def _validate_fio(fio: str) -> None:
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("fio must be a non-empty string")

def _validate_group(group: str) -> None:
    if not isinstance(group, str) or not group.strip():
        raise ValueError("group must be a non-empty string")

def _validate_birthdate(birthdate: str) -> None:
    if not isinstance(birthdate, str):
        raise ValueError("birthdate must be a string")
    try:
        bd = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError(f"birthdate '{birthdate}' is not a valid ISO date (YYYY-MM-DD)")
    if bd > date.today():
        raise ValueError("birthdate cannot be in the future")

def _validate_gpa(gpa: float) -> float:
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa must be a number (int or float), not bool")
    gpa_float = float(gpa)
    if not (0.0 <= gpa_float <= 5.0):
        raise ValueError("gpa must be between 0 and 5")
    return gpa_float

def make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict:
    _validate_fio(fio)
    _validate_birthdate(birthdate)
    _validate_group(group)
    gpa_float = _validate_gpa(gpa)
    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": gpa_float,
    }

def validate_student(rec: dict) -> None:
    if not isinstance(rec, dict):
        raise ValueError("record must be a dict")
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError("invalid key set: must be exactly " + str(STUDENT_FIELDS))
    _validate_fio(rec["fio"])
    _validate_birthdate(rec["birthdate"])
    _validate_group(rec["group"])
    _validate_gpa(rec["gpa"])

def student_age(rec: dict, today: Optional[date] = None) -> int:
    bd = date.fromisoformat(rec["birthdate"])
    if today is None:
        today = date.today()
    age = today.year - bd.year
    if (today.month, today.day) < (bd.month, bd.day):
        age -= 1
    return age

def format_student(rec: dict) -> str:
    fio_parts = rec["fio"].split()
    if len(fio_parts) >= 2:
        initials = f"{fio_parts[0]} {fio_parts[1][0]}."
        if len(fio_parts) >= 3:
            initials += f"{fio_parts[2][0]}."
    else:
        initials = rec["fio"]
    age = student_age(rec)
    return f"{initials} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"

def student_to_dict(rec: dict) -> dict:
    validate_student(rec)
    return rec.copy()

def student_from_dict(d: dict) -> dict:
    if not isinstance(d, dict):
        raise ValueError("input must be a dict")
    try:
        fio, birthdate, group, gpa = d["fio"], d["birthdate"], d["group"], d["gpa"]
    except KeyError as e:
        raise ValueError(f"missing required field: {e.args[0]}")
    try:
        gpa_float = float(gpa)
    except (TypeError, ValueError):
        raise ValueError("gpa must be convertible to float")
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa_float}
    validate_student(rec)
    return rec