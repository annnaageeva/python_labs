import json
from pathlib import Path
from src.lab08.models import format_student, student_from_dict, student_to_dict


def students_to_json(students: list[dict], path: str) -> None:
    """Сохраняет список записей в JSON-файл."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    data = [student_to_dict(student) for student in students]

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def students_from_json(path: str) -> list[dict]:
    """
    Читает записи студентов из JSON-файла.
    Политика skip: битые записи пропускаются,
    в конце выводится, сколько пропущено и почему.
    """
    with Path(path).open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("JSON должен содержать массив записей")

    students = []
    errors = []

    for number, item in enumerate(data, start=1):
        try:
            students.append(student_from_dict(item))
        except ValueError as error:
            errors.append(f"запись {number}: {error}")

    if errors:
        print(f"Пропущено записей: {len(errors)}")

        for error in errors:
            print(error)

    return students


def main() -> None:
    """Показывает работу с корректными и битыми записями."""
    print("Корректные записи:")
    students = students_from_json("data/lab08/students_input.json")

    for student in students:
        print(format_student(student))

    students_to_json(students, "data/lab08/students_output.json")

    # Читаем сохранённый файл и сравниваем с исходными записями.
    loaded = students_from_json("data/lab08/students_output.json")
    print("Записи после чтения совпадают:", loaded == students)

    print()
    print("Файл с битыми записями:")
    bad = students_from_json("data/lab08/students_bad.json")
    print(f"Загружено записей: {len(bad)}")


if __name__ == "__main__":
    main()