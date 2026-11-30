"""Сериализация и десериализация списка записей Student в/из JSON."""
import json
from typing import List
from .models import student_to_dict, student_from_dict

def students_to_json(students: List[dict], path: str) -> None:
    data = [student_to_dict(s) for s in students]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def students_from_json(path: str) -> List[dict]:
    """
    Читает JSON-файл со списком записей.
    Если хотя бы одна запись битая — выбрасывает ValueError (политика "падаем").
    """
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    if not isinstance(raw, list):
        raise ValueError("JSON root must be an array")
    
    result = []
    for idx, item in enumerate(raw):
        try:
            rec = student_from_dict(item)
            result.append(rec)
        except ValueError as e:
            # Политика: падаем при первой же ошибке
            raise ValueError(f"record #{idx}: {e}") from e
    return result