#!/bin/bash
FILE=test_schedule.json
rm -f $FILE

class_schedule --help
class_schedule --file $FILE add --date 2026-12-10 --time 10:00 --subject "Алгебра" --place "Ауд. 101"
class_schedule --file $FILE add --date 2026-12-10 --time 10:00 --subject "Физика" --place "Ауд. 202"
class_schedule --file $FILE show --date 2026-12-10
class_schedule --file $FILE show --date 2026-12-08 --period week
class_schedule --file $FILE free --date 2026-12-10
class_schedule --file $FILE assign --date 2026-12-10 --time 10:00 --subject "Алгебра" --teacher "Иванов И.И."
class_schedule --file $FILE conflicts
class_schedule --file $FILE remove --date 2026-12-10 --time 10:00 --subject "Физика"
class_schedule --file $FILE conflicts

# ошибочные данные
class_schedule add --date 2026-13-45 --time 10:00 --subject "X" --place "Y"
class_schedule add --date 2026-12-10 --time 25:99 --subject "X" --place "Y"

rm -f $FILE
