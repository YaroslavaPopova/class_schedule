#!/usr/bin/env python3
from enum import Enum

DATE_PATTERN = r'^\d{4}-\d{2}-\d{2}$'
TIME_PATTERN = r'^\d{2}:\d{2}$'
DEFAULT_DAY_START = '08:00'
DEFAULT_DAY_END = '20:00'
DAYS_IN_WEEK = 7
FILE_READ_MODE = 'r'
FILE_WRITE_MODE = 'w'


class PeriodType(Enum):
    """Перечисление допустимых периодов для вывода расписания."""
    DAY = 'day'
    WEEK = 'week'


class ConflictStatus(Enum):
    """Перечисление статусов проверки конфликтов в расписании."""
    NO_CONFLICT = 'no_conflict'
    CONFLICT = 'conflict'


if __name__ == '__main__':
    print(f"Периоды: {PeriodType.DAY.value}, {PeriodType.WEEK.value}")
