#!/usr/bin/env python3
from .event import Event, validate_date
from .schedule import sort_events_by_datetime


def link_teacher_to_event(teacher: "Teacher", event: Event) -> None:
    """
    Связывает преподавателя и учебное занятие.

    :param teacher: объект преподавателя
    :type teacher: Teacher
    :param event: объект события
    :type event: Event
    :return: None
    :rtype: None
    """
    if not isinstance(teacher, Teacher):
        raise TypeError("Ожидается объект класса Teacher")
    if not isinstance(event, Event):
        raise TypeError("Ожидается объект класса Event")
    teacher.assign_event(event)


class Person:
    """Базовый класс человека."""

    def __init__(self, name: str) -> None:
        """
        Инициализирует человека с указанным именем.

        :param name: имя или ФИО человека
        :type name: str
        :return: None
        :rtype: None
        """
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя не может быть пустым")
        self._name = name.strip()

    def get_name(self) -> str:
        """
        Возвращает имя человека.

        :return: имя или ФИО
        :rtype: str
        """
        return self._name


class Teacher(Person):
    """Класс преподавателя, наследуемый от Person."""

    def __init__(self, name: str) -> None:
        """
        Инициализирует преподавателя и его список занятий.

        :param name: имя или ФИО преподавателя
        :type name: str
        :return: None
        :rtype: None
        """
        super().__init__(name)
        self._events: list[Event] = []

    def assign_event(self, event: Event) -> None:
        """
        Привязывает событие к преподавателю и записывает имя преподавателя в событие.

        :param event: учебное занятие
        :type event: Event
        :return: None
        :rtype: None
        """
        if not isinstance(event, Event):
            raise TypeError("Можно привязать только объект класса Event")
        event.set_teacher(self._name)
        if event not in self._events:
            self._events.append(event)

    def get_schedule(self, date: str | None = None) -> list[Event]:
        """
        Возвращает расписание занятий преподавателя.

        :param date: необязательная дата фильтрации в формате ГГГГ-ММ-ДД
        :type date: str | None
        :return: отсортированный список занятий преподавателя
        :rtype: list[Event]
        """
        if date is not None:
            validate_date(date)
            filtered = [item for item in self._events if item.get_date() == date]
            return sort_events_by_datetime(filtered)
        return sort_events_by_datetime(self._events)

    def has_conflicts(self) -> list[tuple[Event, Event]]:
        """
        Проверяет наличие конфликтов в расписании преподавателя.

        :return: список пар конфликтующих занятий
        :rtype: list[tuple[Event, Event]]
        """
        ordered = self.get_schedule()
        conflicts: list[tuple[Event, Event]] = []
        for i in range(len(ordered)):
            for j in range(i + 1, len(ordered)):
                if ordered[i].conflicts_with(ordered[j]):
                    conflicts.append((ordered[i], ordered[j]))
        return conflicts


if __name__ == '__main__':
    demo_teacher = Teacher("Иванов И.И.")
    demo_event = Event("2026-12-10", "12:00", "Физика", "Ауд. 202")
    link_teacher_to_event(demo_teacher, demo_event)
    print(demo_event)

