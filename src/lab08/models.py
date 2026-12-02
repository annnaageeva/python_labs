from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def validate_student(rec: dict) -> None:
    """
    Проверяет запись студента.
    Если набор ключей или значение поля неверные,
    возникает ValueError.
    """
    if not isinstance(rec, dict):
        raise ValueError("Запись должна быть словарём")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError(f"Неверный набор ключей, нужны: {STUDENT_FIELDS}")

    if not isinstance(rec["fio"], str) or not rec["fio"].strip():
        raise ValueError("fio: должна быть непустая строка")

    if not isinstance(rec["group"], str) or not rec["group"].strip():
        raise ValueError("group: должна быть непустая строка")

    birthdate = rec["birthdate"]

    if not isinstance(birthdate, str):
        raise ValueError("birthdate: должна быть строка")

    # fromisoformat понимает и 20070514, поэтому отдельно проверяем дефисы.
    if len(birthdate) != 10 or birthdate[4] != "-" or birthdate[7] != "-":
        raise ValueError(f"birthdate: нужен формат YYYY-MM-DD, получено {birthdate}")

    try:
        birth = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError(f"birthdate: такой даты не существует: {birthdate}")

    if birth > date.today():
        raise ValueError(f"birthdate: дата в будущем: {birthdate}")

    gpa = rec["gpa"]

    # bool является подтипом int, поэтому проверяем его отдельно.
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa: должно быть число")

    if not 0 <= gpa <= 5:
        raise ValueError(f"gpa: должно быть от 0 до 5, получено {gpa}")


def make_student(fio, birthdate, group, gpa) -> dict:
    """Создаёт запись студента и проверяет каждое поле."""
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(rec)
    rec['gpa'] = float(gpa)
    return rec


def student_age(rec: dict, today=None) -> int:
    """Возвращает количество полных лет на дату today."""
    if today is None:
        today = date.today()

    birth = date.fromisoformat(rec["birthdate"])
    age = today.year - birth.year

    # День рождения в этом году ещё не наступил.
    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1

    return age


def format_student(rec: dict) -> str:
    """Возвращает строку вида: Иванов И.И. (группа), 19 лет, GPA 4.30"""
    parts = rec["fio"].split()
    surname = parts[0]

    # Инициалы, как в ЛР1.
    initials = ""
    for part in parts[1:]:
        initials += part[0].upper() + "."

    name = f"{surname} {initials}".strip()
    age = student_age(rec)

    if age % 10 == 1 and age % 100 != 11:
        word = "год"
    elif age % 10 in (2, 3, 4) and age % 100 not in (12, 13, 14):
        word = "года"
    else:
        word = "лет"

    return f"{name} ({rec['group']}), {age} {word}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    """Возвращает копию записи для сериализации."""
    validate_student(rec)
    return dict(rec)


def student_from_dict(d: dict) -> dict:
    """
    Создаёт запись из словаря.
    Берутся только нужные ключи, лишние отбрасываются.
    """
    if not isinstance(d, dict):
        raise ValueError("Запись должна быть словарём")

    for field in STUDENT_FIELDS:
        if field not in d:
            raise ValueError(f"{field}: поле отсутствует")

    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])
