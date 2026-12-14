# class_schedule

Пакет и CLI-утилита для управления учебным расписанием занятий и преподавателей из командной строки. Позволяет добавлять и удалять события, назначать преподавателей на занятия, искать свободные временные слоты, выводить расписание на день или неделю и находить конфликты расписаний.

### Требования

Используются только стандартные библиотеки Python 3 (внешние зависимости не требуются).

### Установка

Создайте и активируйте виртуальное окружение, затем установите пакет:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

Также пакет можно установить напрямую с GitHub:

```bash
pip install git+https://github.com/YaroslavaPopova/class_schedule.git
```

### Использование

Просмотр справки по всем командам и флагам:

```bash
class_schedule --help
```

Примеры основных команд (флаг `--file` указывает путь к JSON-файлу для сохранения расписания):

* **Добавить занятие:**
  ```bash
  class_schedule --file schedule.json add --date 2026-12-10 --time 10:00 --subject "Алгебра" --place "Ауд. 101"
  ```
* **Привязать преподавателя к занятию:**
  ```bash
  class_schedule --file schedule.json assign --date 2026-12-10 --time 10:00 --subject "Алгебра" --teacher "Иванов И.И."
  ```
* **Показать расписание на день или неделю (`day` / `week`):**
  ```bash
  class_schedule --file schedule.json show --date 2026-12-10 --period day
  ```
* **Найти свободные временные слоты на дату:**
  ```bash
  class_schedule --file schedule.json free --date 2026-12-10
  ```
* **Проверить конфликты в расписании:**
  ```bash
  class_schedule --file schedule.json conflicts
  ```
* **Удалить занятие:**
  ```bash
  class_schedule --file schedule.json remove --date 2026-12-10 --time 10:00 --subject "Алгебра"
  ```

### Автор

*Ярослава Попова, 2 курс СПБПУ, почта: yaroslavapopova2006@gmail.com*
