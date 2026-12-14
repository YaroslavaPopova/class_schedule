#!/bin/bash
FILE=test_schedule.json
rm -f $FILE

echo "=== Вызов без аргументов (меню help) ==="
class_schedule

echo "=== Добавляем занятие: Алгебра 2026-12-10 10:00 ==="
class_schedule --file $FILE add --date 2026-12-10 --time 10:00 --subject "Алгебра" --place "Ауд. 101"

echo "=== Добавляем Физику на то же время (будет конфликт) ==="
class_schedule --file $FILE add --date 2026-12-10 --time 10:00 --subject "Физика" --place "Ауд. 202"

echo "=== Расписание на день ==="
class_schedule --file $FILE show --date 2026-12-10

echo "=== Расписание на неделю ==="
class_schedule --file $FILE show --date 2026-12-08 --period week

echo "=== Свободное время ==="
class_schedule --file $FILE free --date 2026-12-10

echo "=== Привязываем преподавателя к Алгебре ==="
class_schedule --file $FILE assign --date 2026-12-10 --time 10:00 --subject "Алгебра" --teacher "Иванов И.И."

echo "=== Проверка конфликтов (ожидается конфликт) ==="
class_schedule --file $FILE conflicts

echo "=== Удаляем Физику ==="
class_schedule --file $FILE remove --date 2026-12-10 --time 10:00 --subject "Физика"

echo "=== Проверка конфликтов снова (конфликтов нет) ==="
class_schedule --file $FILE conflicts

echo "=== Ошибка: неверная дата ==="
class_schedule add --date 2026-13-45 --time 10:00 --subject "X" --place "Y"

echo "=== Ошибка: неверное время ==="
class_schedule add --date 2026-12-10 --time 25:99 --subject "X" --place "Y"

rm -f $FILE
