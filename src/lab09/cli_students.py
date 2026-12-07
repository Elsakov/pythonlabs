import argparse
import csv
import sys
from pathlib import Path

# Все функции собраны здесь, чтобы не было ошибок импорта
HEADER = ("fio", "birthdate", "group", "gpa")

def ensure_storage(path: Path) -> None:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(",".join(HEADER) + "\n", encoding="utf-8")

def load_students(path: Path) -> list[dict]:
    ensure_storage(path)
    with path.open("r", encoding="utf-8-sig", newline="") as f: # utf-8-sig спасает от ошибок Excel
        reader = csv.DictReader(f)
        students = []
        for row in reader:
            try:
                row["gpa"] = float(row["gpa"])
                students.append(row)
            except (ValueError, TypeError):
                continue
        return students

def save_students(path: Path, students: list[dict]) -> None:
    ensure_storage(path)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)

def main():
    parser = argparse.ArgumentParser(description="Управление студентами")
    parser.add_argument("--db", default="data/lab09/students.csv", help="Путь к файлу")
    
    sub = parser.add_subparsers(dest="command", required=True)
    
    p_list = sub.add_parser("list", help="Показать всех")
    p_list.add_argument("--sort", choices=["fio", "gpa"], default=None)
    
    p_find = sub.add_parser("find", help="Поиск по ФИО")
    p_find.add_argument("--q", required=True)
    
    p_add = sub.add_parser("add", help="Добавить")
    p_add.add_argument("--fio", required=True)
    p_add.add_argument("--birthdate", required=True)
    p_add.add_argument("--group", required=True)
    p_add.add_argument("--gpa", required=True, type=float)

    p_remove = sub.add_parser("remove", help="Удалить")
    p_remove.add_argument("--fio", required=True)

    p_update = sub.add_parser("update", help="Обновить")
    p_update.add_argument("--fio", required=True)
    p_update.add_argument("--gpa", type=float)
    p_update.add_argument("--group")
    
    sub.add_parser("stats", help="Статистика")

    args = parser.parse_args()
    db_path = Path(args.db)
    students = load_students(db_path)

    # --- ВЫВОД СПИСКА ---
    if args.command == "list":
        if not students:
            print("База данных пуста.")
            return
        if args.sort == "gpa":
            students.sort(key=lambda s: s["gpa"])
        elif args.sort == "fio":
            students.sort(key=lambda s: s["fio"])
        for s in students:
            print(f"{s['fio']} | {s['birthdate']} | {s['group']} | gpa={s['gpa']}")

    # --- ПОИСК ---
    elif args.command == "find":
        found = [s for s in students if args.q.lower() in s["fio"].lower()]
        if not found:
            print("Ничего не найдено.")
        for s in found:
            print(f"{s['fio']} | {s['birthdate']} | {s['group']} | gpa={s['gpa']}")

    # --- ДОБАВЛЕНИЕ ---
    elif args.command == "add":
        new_student = {"fio": args.fio, "birthdate": args.birthdate, "group": args.group, "gpa": args.gpa}
        students.append(new_student)
        save_students(db_path, students)
        print(f"Студент {args.fio} добавлен.")

    # --- УДАЛЕНИЕ ---
    elif args.command == "remove":
        new_students = [s for s in students if s["fio"] != args.fio]
        save_students(db_path, new_students)
        print(f"Удалено записей: {len(students) - len(new_students)}")

    # --- ОБНОВЛЕНИЕ ---
    elif args.command == "update":
        updated = False
        for s in students:
            if s["fio"] == args.fio:
                if args.gpa is not None: s["gpa"] = args.gpa
                if args.group is not None: s["group"] = args.group
                updated = True
                break
        if updated:
            save_students(db_path, students)
            print(f"Данные {args.fio} обновлены.")
        else:
            print(f"Студент {args.fio} не найден.")

    # --- СТАТИСТИКА ---
    elif args.command == "stats":
        if not students:
            print("Нет данных для статистики.")
            return
        gpas = [s["gpa"] for s in students]
        print(f"Всего студентов: {len(students)}")
        print(f"Средний балл: {sum(gpas)/len(gpas):.2f}")
        print(f"Максимальный балл: {max(gpas)}")

# ВОТ ЭТА СТРОКА БЫЛА ПРОПУЩЕНА ИЛИ НЕ СРАБАТЫВАЛА РАНЬШЕ
if __name__ == "__main__":
    main()