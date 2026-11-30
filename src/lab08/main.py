"""Демонстрация работы лабораторной №8."""
import sys
import os
from datetime import date
from src.lab08.models import make_student, validate_student, student_age, format_student
from src.lab08.serialize import students_to_json, students_from_json

# Включаем поддержку русского языка в Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

def main():
    print("\n")
    os.makedirs("data/lab08", exist_ok=True)

    print("1. Создание записи через make_student и её проверка:")
    student = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    validate_student(student)
    print(f"   Данные: {student}")
    print(f"   Возраст: {student_age(student)} лет")
    print(f"   Форматированный вывод: {format_student(student)}\n")

    print("2. Загрузка списка студентов из JSON:")
    students = students_from_json("data/lab08/students_input.json")
    print(f"   Успешно загружено {len(students)} записей.\n")

    print("3. Сохранение списка в JSON:")
    students_to_json(students, "data/lab08/students_output.json")
    print("   Файл сохранен: data/lab08/students_output.json\n")

    print("4. Проверка обработки битых данных:")
    try:
        print("   Пытаемся прочитать файл с неверной датой (2003-02-30)...")
        students_from_json("data/lab08/students_bad.json")
    except ValueError as e:
        print(f"   [УСПЕХ] Ошибка перехвачена: {e}\n")

if __name__ == "__main__":
    main()