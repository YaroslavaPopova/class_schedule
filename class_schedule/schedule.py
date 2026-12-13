#!/usr/bin/env python3
import json
from datetime import datetime, timedelta
from .constants import (
    DAYS_IN_WEEK,
    DEFAULT_DAY_END,
    DEFAULT_DAY_START,
    FILE_READ_MODE,
    FILE_WRITE_MODE,
)
from .event import Event, validate_date, validate_time


def sort_events_by_datetime(events: list[Event]) -> list[Event]:
    """
    Сортирует список событий по возрастанию даты и времени.

    :param events: список событий
    :type events: list[Event]
    :return: новый отсортированный список событий
    :rtype: list[Event]
    """
    sorted_list = events.copy()
    sorted_list.sort(key=lambda item: item.to_datetime())
    return sorted_list


class Schedule:
    """Класс для хранения и управления списком учебных занятий."""

    def __init__(self, events: list[Event] | None = None) -> None:
        """
        Инициализирует расписание с опциональным начальным списком событий.

        :param events: начальный список событий
        :type events: list[Event] | None
        :return: None
        :rtype: None
        """
        if events is None:
            self._events: list[Event] = []
        else:
            self._events = [item for item in events if isinstance(item, Event)]

    def get_events(self) -> list[Event]:
        """
        Возвращает копию отсортированного списка всех событий.

        :return: список событий
        :rtype: list[Event]
        """
        return sort_events_by_datetime(self._events)

    def add_event(self, event: Event) -> None:
        """
        Добавляет новое событие в расписание.

        :param event: объект события
        :type event: Event
        :return: None
        :rtype: None
        """
        if not isinstance(event, Event):
            raise TypeError("Можно добавлять только объекты класса Event")
        self._events.append(event)

    def remove_event(self, date: str, time: str, subject: str | None = None) -> bool:
        """
        Удаляет первое событие, совпадающее по дате, времени и предмету.

        :param date: дата события в формате ГГГГ-ММ-ДД
        :type date: str
        :param time: время события в формате ЧЧ:ММ
        :type time: str
        :param subject: необязательное название предмета
        :type subject: str | None
        :return: True, если событие найдено и удалено, иначе False
        :rtype: bool
        """
        validate_date(date)
        validate_time(time)
        for index, item in enumerate(self._events):
            same_slot = item.get_date() == date and item.get_time() == time
            same_subject = subject is None or item.get_subject().casefold() == subject.casefold()
            if same_slot and same_subject:
                self._events.pop(index)
                return True
        return False

    def find_events(self, subject: str | None = None, date: str | None = None) -> list[Event]:
        """
        Ищет события по предмету и/или дате.

        :param subject: название предмета для поиска
        :type subject: str | None
        :param date: дата для фильтрации
        :type date: str | None
        :return: список найденных событий
        :rtype: list[Event]
        """
        if date is not None:
            validate_date(date)
        matched: list[Event] = []
        for item in self._events:
            if date is not None and item.get_date() != date:
                continue
            if subject is not None and subject.casefold() not in item.get_subject().casefold():
                continue
            matched.append(item)
        return sort_events_by_datetime(matched)

    def get_day_schedule(self, date: str) -> list[Event]:
        """
        Возвращает расписание занятий на указанный день.

        :param date: дата в формате ГГГГ-ММ-ДД
        :type date: str
        :return: отсортированный список событий на день
        :rtype: list[Event]
        """
        return self.find_events(date=date)

    def get_week_schedule(self, start_date: str) -> list[Event]:
        """
        Возвращает расписание занятий на 7 дней начиная с указанной даты.

        :param start_date: дата начала недели в формате ГГГГ-ММ-ДД
        :type start_date: str
        :return: отсортированный список событий за неделю
        :rtype: list[Event]
        """
        validate_date(start_date)
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = start_dt + timedelta(days=DAYS_IN_WEEK - 1)
        weekly: list[Event] = []
        for item in self._events:
            item_dt = datetime.strptime(item.get_date(), "%Y-%m-%d")
            if start_dt <= item_dt <= end_dt:
                weekly.append(item)
        return sort_events_by_datetime(weekly)

    def find_free_time(
        self,
        date: str,
        start_time: str = DEFAULT_DAY_START,
        end_time: str = DEFAULT_DAY_END,
    ) -> list[str]:
        """
        Находит свободные часовые слоты в указанный день.

        :param date: дата для поиска свободного времени
        :type date: str
        :param start_time: начало учебного дня в формате ЧЧ:ММ
        :type start_time: str
        :param end_time: конец учебного дня в формате ЧЧ:ММ
        :type end_time: str
        :return: список свободных временных меток
        :rtype: list[str]
        """
        validate_date(date)
        validate_time(start_time)
        validate_time(end_time)
        busy_times = {item.get_time() for item in self.get_day_schedule(date)}
        current_dt = datetime.strptime(start_time, "%H:%M")
        end_dt = datetime.strptime(end_time, "%H:%M")
        free_slots: list[str] = []
        while current_dt <= end_dt:
            slot = current_dt.strftime("%H:%M")
            if slot not in busy_times:
                free_slots.append(slot)
            current_dt += timedelta(hours=1)
        return free_slots

    def check_conflicts(self) -> list[tuple[Event, Event]]:
        """
        Проверяет наличие пересекающихся по времени событий в расписании.

        :return: список пар конфликтующих событий
        :rtype: list[tuple[Event, Event]]
        """
        ordered = self.get_events()
        conflicts: list[tuple[Event, Event]] = []
        for i in range(len(ordered)):
            for j in range(i + 1, len(ordered)):
                if ordered[i].conflicts_with(ordered[j]):
                    conflicts.append((ordered[i], ordered[j]))
        return conflicts

    def save_to_file(self, filepath: str) -> None:
        """
        Сохраняет текущее расписание в JSON-файл.

        :param filepath: путь к файлу для сохранения
        :type filepath: str
        :return: None
        :rtype: None
        """
        data = [item.to_dict() for item in self.get_events()]
        with open(filepath, FILE_WRITE_MODE, encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def load_from_file(self, filepath: str) -> None:
        """
        Загружает расписание из JSON-файла.

        :param filepath: путь к файлу с расписанием
        :type filepath: str
        :return: None
        :rtype: None
        """
        with open(filepath, FILE_READ_MODE, encoding="utf-8") as file:
            data = json.load(file)
        self._events = []
        for row in data:
            event = Event(
                date=row["date"],
                time=row["time"],
                subject=row["subject"],
                place=row["place"],
                teacher_name=row.get("teacher_name", ""),
            )
            self._events.append(event)


if __name__ == '__main__':
    demo_schedule = Schedule([Event("2026-12-10", "10:00", "Алгебра", "Ауд. 101")])
    print(f"Событий в расписании: {len(demo_schedule.get_events())}")

