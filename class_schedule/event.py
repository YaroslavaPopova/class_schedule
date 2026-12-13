#!/usr/bin/env python3
import re
from datetime import datetime
from .constants import DATE_PATTERN, TIME_PATTERN


def validate_date(date_str: str) -> str:
    """
    Проверяет корректность строки с датой в формате ГГГГ-ММ-ДД.

    :param date_str: строка с датой
    :return: проверенная строка с датой
    """
    if not isinstance(date_str, str) or not re.search(DATE_PATTERN, date_str):
        raise ValueError("Дата должна быть в формате ГГГГ-ММ-ДД")
    datetime.strptime(date_str, "%Y-%m-%d")
    return date_str


def validate_time(time_str: str) -> str:
    """
    Проверяет корректность строки со временем в формате ЧЧ:ММ.

    :param time_str: строка со временем
    :return: проверенная строка со временем
    """
    if not isinstance(time_str, str) or not re.search(TIME_PATTERN, time_str):
        raise ValueError("Время должно быть в формате ЧЧ:ММ")
    datetime.strptime(time_str, "%H:%M")
    return time_str


class TimeSlot:
    """Базовый класс временного слота с датой и временем."""

    def __init__(self, date: str, time: str) -> None:
        """
        Инициализирует временной слот.

        :param date: дата в формате ГГГГ-ММ-ДДr
        :param time: время в формате ЧЧ:ММ
        :return: None
        """
        self._date = validate_date(date)
        self._time = validate_time(time)

    def get_date(self) -> str:
        """
        Возвращает дату слота.

        :return: дата в формате ГГГГ-ММ-ДД
        """
        return self._date

    def get_time(self) -> str:
        """
        Возвращает время слота.

        :return: время в формате ЧЧ:ММ
        """
        return self._time

    def to_datetime(self) -> datetime:
        """
        Преобразует дату и время слота в объект datetime.

        :return: объект даты и времени
        """
        return datetime.strptime(f"{self._date} {self._time}", "%Y-%m-%d %H:%M")


class Event(TimeSlot):
    """Класс учебного занятия, наследуемый от TimeSlot."""

    def __init__(self, date: str, time: str, subject: str, place: str, teacher_name: str = "") -> None:
        """
        Инициализирует событие расписания.

        :param date: дата занятия в формате ГГГГ-ММ-ДД
        :param time: время начала занятия в формате ЧЧ:ММ
        :param subject: название учебного предмета
        :param place: аудитория или место проведения
        :param teacher_name: имя преподавателя
        :return: None
        """
        super().__init__(date, time)
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("Название предмета не может быть пустым")
        if not isinstance(place, str) or not place.strip():
            raise ValueError("Место проведения не может быть пустым")
        if not isinstance(teacher_name, str):
            raise ValueError("Имя преподавателя должно быть строкой")
        self._subject = subject.strip()
        self._place = place.strip()
        self._teacher_name = teacher_name.strip()

    def get_subject(self) -> str:
        """
        Возвращает название предмета.

        :return: название предмета
        """
        return self._subject

    def get_place(self) -> str:
        """
        Возвращает место проведения занятия.

        :return: аудитория или место
        """
        return self._place

    def get_teacher(self) -> str:
        """
        Возвращает имя привязанного преподавателя.

        :return: имя преподавателя или пустая строка
        """
        return self._teacher_name

    def set_teacher(self, teacher_name: str) -> None:
        """
        Назначает преподавателя на занятие.

        :param teacher_name: имя преподавателя
        :return: None
        """
        if not isinstance(teacher_name, str) or not teacher_name.strip():
            raise ValueError("Имя преподавателя не может быть пустым")
        self._teacher_name = teacher_name.strip()

    def conflicts_with(self, other: "Event") -> bool:
        """
        Проверяет, совпадает ли время занятия с другим событием.

        :param other: другое событие для сравнения
        :return: True, если дата и время совпадают
        """
        if not isinstance(other, Event):
            raise TypeError("Сравнение возможно только с объектом Event")
        return self._date == other.get_date() and self._time == other.get_time()

    def to_dict(self) -> dict[str, str]:
        """
        Преобразует событие в словарь для сохранения.

        :return: словарь с полями события
        """
        return {
            "date": self._date,
            "time": self._time,
            "subject": self._subject,
            "place": self._place,
            "teacher_name": self._teacher_name,
        }

    def __str__(self) -> str:
        """
        Возвращает строковое представление занятия.

        :return: отформатированная строка с данными занятия
        """
        teacher_part = f", преподаватель: {self._teacher_name}" if self._teacher_name else ""
        return f"{self._date} {self._time} | {self._subject} ({self._place}{teacher_part})"


if __name__ == '__main__':
    sample = Event("2026-12-10", "10:00", "Программирование", "Ауд. 305")
    print(sample)

