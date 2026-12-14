"""
Модуль бизнес-логики: определение времени года по дате.
Северное полушарие (Беларусь), календарные границы сезонов.
"""

import datetime


# ============ Пользовательские исключения ============

class SeasonAppError(Exception):
    """Базовое исключение приложения."""
    pass


class InvalidInputError(SeasonAppError):
    """Введены не числа / пустые поля."""
    pass


class InvalidDateError(SeasonAppError):
    """Дата не существует (31 апреля, 30 февраля, 29.02 в невисокосный год и т.п.)."""
    pass


# ============ Бизнес-логика ============

def get_season(day: int, month: int, year: int) -> str:
    """
    Возвращает название времени года по дате (северное полушарие).

    :param day:   день (1..31)
    :param month: месяц (1..12)
    :param year:  год (нужен для проверки 29 февраля)
    :raises InvalidDateError: если такой даты не существует
    :return: 'Зима' | 'Весна' | 'Лето' | 'Осень'
    """
    # Проверка существования даты через стандартную библиотеку —
    # datetime сам отловит 31.04, 30.02, 29.02 в невисокосный год и т.д.
    try:
        datetime.date(year, month, day)
    except ValueError as e:
        raise InvalidDateError(
            f"Даты {day:02d}.{month:02d}.{year} не существует. "
            f"Проверьте день, месяц и год."
        ) from e

    # Календарные границы сезонов (северное полушарие)
    if month in (12, 1, 2):
        return "Зима"
    if month in (3, 4, 5):
        return "Весна"
    if month in (6, 7, 8):
        return "Лето"
    return "Осень"  # 9, 10, 11


def parse_date(day_str: str, month_str: str, year_str: str) -> tuple[int, int, int]:
    """
    Парсит строки из полей ввода в целые числа.

    :raises InvalidInputError: если поле пустое или не число
    :return: (day, month, year)
    """
    fields = {"День": day_str, "Месяц": month_str, "Год": year_str}
    values = {}

    for name, raw in fields.items():
        raw = raw.strip()
        if not raw:
            raise InvalidInputError(f"Поле «{name}» не заполнено.")
        try:
            values[name] = int(raw)
        except ValueError as e:
            raise InvalidInputError(
                f"Поле «{name}» должно быть целым числом, получено: «{raw}»."
            ) from e

    return values["День"], values["Месяц"], values["Год"]

def get_season_hint(season: str) -> str:
    """Возвращает краткую подсказку по времени года."""
    hints = {
        "Зима": "Холодно, одевайтесь теплее!",
        "Весна": "Природа просыпается.",
        "Лето": "Самое тёплое время года.",
        "Осень": "Время собирать урожай.",
    }
    return hints.get(season, "")