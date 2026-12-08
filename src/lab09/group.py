
import csv
from pathlib import Path

from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student,
)

HEADER = STUDENT_FIELDS 


def ensure_storage(path: str | Path) -> None:
    """Создать файл с заголовком, если его ещё нет (и создать каталоги)."""
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            ",".join(HEADER) + "\n",
            encoding="utf-8",
        )


def load_students(path: str | Path) -> list[dict]:
    """Прочитать все записи из CSV. Каждая строка проходит student_from_dict."""
    path = Path(path)
    ensure_storage(path) 

    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(HEADER):
            raise ValueError(
                f"Неверный заголовок CSV: {reader.fieldnames}, ожидается {list(HEADER)}"
            )
        students = []
        for row in reader:
            students.append(student_from_dict(row))
        return students


def save_students(path: str | Path, students: list[dict]) -> None:
    """Перезаписать файл целиком."""
    path = Path(path)
    ensure_storage(path)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)

def add_student(path: str | Path, student: dict) -> None:

    students = load_students(path)

   
    if any(s["fio"] == student["fio"] for s in students):
        raise ValueError(f"Студент с ФИО «{student['fio']}» уже существует")

    
    if not validate_student(student):
        raise ValueError(f"Некорректная запись студента: {student}")

    students.append(student)
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """
    Получить всех студентов.
    sort_by ∈ {None, "fio", "gpa"}. Иначе — ValueError.
    """
    students = load_students(path)

    if sort_by is None:
        return students
    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])
    if sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])
    raise ValueError(f"Неизвестный ключ сортировки: {sort_by}")


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Найти всех, у кого substr входит в ФИО (без учёта регистра)."""
    students = load_students(path)
    lower_substr = substr.lower()
    return [s for s in students if lower_substr in s["fio"].lower()]


def remove_student(path: str | Path, fio: str) -> int:
    """Удалить ВСЕ записи с указанным ФИО. Вернуть количество удалённых."""
    students = load_students(path)
    filtered = [s for s in students if s["fio"] != fio]
    removed_count = len(students) - len(filtered)
    if removed_count:
        save_students(path, filtered)
    return removed_count


def update_student(path: str | Path, fio: str, **fields) -> bool:
    students = load_students(path)

    for key in fields:
        if key not in HEADER:
            raise KeyError(f"Неизвестное поле: {key}")

    for student in students:
        if student["fio"] == fio:
            updated = {**student, **fields}
            if not validate_student(updated):
                raise ValueError(f"Некорректные данные после обновления: {updated}")

            # Заменяем запись в списке
            idx = students.index(student)
            students[idx] = updated
            save_students(path, students)
            return True

    return False

def stats(path: str | Path) -> dict:
    students = load_students(path)
    if not students:
        return {
            "count": 0,
            "min_gpa": None,
            "max_gpa": None,
            "avg_gpa": None,
            "groups": {},
            "top_5_students": [],
        }

    gpas = [s["gpa"] for s in students]
    groups: dict[str, int] = {}
    for s in students:
        groups[s["group"]] = groups.get(s["group"], 0) + 1
    top5 = sorted(students, key=lambda s: s["gpa"], reverse=True)[:5]
    top_5_students = [{"fio": s["fio"], "gpa": s["gpa"]} for s in top5]

    return {
        "count": len(students),
        "min_gpa": min(gpas),
        "max_gpa": max(gpas),
        "avg_gpa": sum(gpas) / len(gpas),
        "groups": groups,
        "top_5_students": top_5_students,
    }