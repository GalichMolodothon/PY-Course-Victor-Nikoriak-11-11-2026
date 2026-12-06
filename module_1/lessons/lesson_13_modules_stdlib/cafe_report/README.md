# Звіт кафе з модулів — проєкт до уроку 13

Проєкт до [уроку 13 «Модулі та стандартна бібліотека»](../../../../docs/modules/m1/lesson_13.md). Звіт кафе з уроку 8, розкладений на чотири модулі й запущений з термінала. У ноутбуці [`note_lesson_13_modules_stdlib.ipynb`](../note_lesson_13_modules_stdlib.ipynb) студенти створюють ті самі модулі через `%%writefile` поруч, у одній теці. Тут кожен модуль уже лежить у своєму пакеті — так виглядає проєкт, що росте (розділи уроку [«Практика»](../../../../docs/modules/m1/lesson_13.md#practice) і [«Поглиблення: пакети»](../../../../docs/modules/m1/lesson_13.md#packages)).

## Запуск

```bash
cd module_1/lessons/lesson_13_modules_stdlib/cafe_report
pip install -r requirements.txt      # один раз: сторонні бібліотеки prettytable і seaborn
python main.py 2024 7                # звіт за липень 2024
python -m reports.report             # звіт по 244 справжніх чеках з seaborn tips (урок 8)
python -m tests.test_cafe_report     # усі перевірки (або: python -m pytest)
```

Усі команди — з теки `cafe_report/`. Модулі всередині пакетів запускають через `-m` і ім'я модуля: `python reports/report.py` впаде з `ModuleNotFoundError: No module named 'rules'`, бо тоді першою текою в `sys.path` стане `reports/`, а не `cafe_report/`.

Крім стандартної бібліотеки, потрібен сторонній пакет `prettytable` (див. розділ [PrettyTable](#prettytable)). Без нього `python main.py` впаде з `ModuleNotFoundError: No module named 'prettytable'`. `seaborn` потрібен лише для `python -m reports.report`: він імпортується всередині `load_tips_orders()`, тож `main.py` і тести працюють і без нього. Перший запуск качає набір `tips` з інтернету, далі seaborn бере його з кешу. Чеки генеруються з фіксованим зерном (`seed=42`), тож звіт щоразу однаковий.

## Файли

```text
cafe_report/
├── main.py                  ← точка входу: python main.py 2024 7
├── requirements.txt         ← сторонні пакети: prettytable, seaborn
├── rules/
│   ├── __init__.py
│   └── rules.py             ← модуль rules.rules
├── orders/
│   ├── __init__.py
│   └── orders.py            ← модуль orders.orders
├── reports/
│   ├── __init__.py
│   └── report.py            ← модуль reports.report
└── tests/
    ├── __init__.py
    └── test_cafe_report.py  ← модуль tests.test_cafe_report
```

| Модуль | Що всередині | Імпортує |
|---|---|---|
| `rules.rules` | `DAYS`, `MONTHS`, `day_from_timestamp`, `meal_type_from_hour` | нічого |
| `orders.orders` | `RawOrder`, `Order`, `generate_raw_orders`, `in_month`, `to_order`, `orders_from_tips`, `load_tips_orders` | `random`, `datetime`, `typing`, `rules.rules`; `seaborn` — лише всередині `load_tips_orders` |
| `reports.report` | `count_by_day`, `revenue_by_day`, `best_day`, `worst_day`, `paint`, `report_table`, `meal_table`, `print_report` | `sys`, `collections`, `prettytable`, `rules.rules` |
| `main` | `main(args)`: аргументи командного рядка → звіт за місяць | `sys`, `calendar`, `orders.orders`, `reports.report`, `rules.rules` |
| `tests.test_cafe_report` | перевірки `assert`-ами | усі модулі проєкту |

Тека тестів — `tests/`, а не `test/`: `test` — пакет стандартної бібліотеки, і своя тека з таким ім'ям його затінила б (розділ уроку «Затінення»).

## PrettyTable

**PrettyTable** — стороння бібліотека, яка красиво показує дані таблицею в консолі. Вона не створює таблиць у базі даних, а лише форматує вивід. Це перший у проєкті модуль не зі стандартної бібліотеки, тому його треба встановити:

```bash
pip install prettytable
```

Імпортується він так само, як стандартний: `from prettytable import PrettyTable`. За PEP 8 сторонні пакети йдуть окремою групою імпортів — після стандартної бібліотеки й перед модулями проєкту (див. початок `reports/report.py`).

### Створення таблиці

```python
from prettytable import PrettyTable

table = PrettyTable()
table.field_names = ["Ім'я", "Вік", "Оцінка"]   # назви стовпців

table.add_row(["Олександр", 22, 85])            # кожен add_row — один рядок
table.add_row(["Марія", 20, 95])
table.add_row(["Іван", 23, 78])

print(table)
```

```text
+-----------+-----+--------+
|    Ім'я   | Вік | Оцінка |
+-----------+-----+--------+
| Олександр |  22 |   85   |
|   Марія   |  20 |   95   |
|    Іван   |  23 |   78   |
+-----------+-----+--------+
```

### Сортування та вирівнювання

```python
table.sortby = "Оцінка"        # сортувати за стовпцем
table.reversesort = True       # від найбільшого до найменшого
table.align["Ім'я"] = "l"      # l — ліворуч, r — праворуч, c — по центру
table.align["Оцінка"] = "r"
print(table)
```

### Таблиця стовпцями

```python
table = PrettyTable()
table.add_column("Мова", ["Python", "Java", "C++"])
table.add_column("Рік", [1991, 1995, 1985])
print(table)
```

> `field_names` задає назви **стовпців**, `add_row()` додає **рядок**, `add_column()` — **стовпець**.

### У звіті кафе

`report_table(orders)` у `reports/report.py` будує таблицю по днях тижня: назви стовпців — `field_names`, кожен день — `add_row`, текст вирівняний ліворуч, числа — праворуч. Функція **повертає** таблицю, а не друкує її: так її можна перевірити в тестах (`table.field_names`, `table.rows`), а друкує `print_report`.

```text
Звіт кафе: липень 2024, днів: 31, чеків: 86
+------+-------+----------+--------------+
| День | Чеків |   Виторг | Середній чек |
+------+-------+----------+--------------+
| пн   |    17 | 14561.67 |       856.57 |
| вт   |     9 |  8332.69 |       925.85 |
| ср   |    17 | 14020.64 |       824.74 |
| чт   |    14 | 10434.54 |       745.32 |
| пт   |    12 |  8032.91 |       669.41 |
| сб   |     6 |  3416.60 |       569.43 |
| нд   |    11 | 10220.77 |       929.16 |
+------+-------+----------+--------------+
+------------+-------+--------+-----------+----------+--------------+
| Прийом їжі | Чеків | Частка |           |   Виторг | Середній чек |
+------------+-------+--------+-----------+----------+--------------+
| вечеря     |    39 |    45% | █████████ | 28570.70 |       732.58 |
| обід       |    27 |    31% | ██████    | 22942.26 |       849.71 |
| інше       |    20 |    23% | █████     | 17506.86 |       875.34 |
+------------+-------+--------+-----------+----------+--------------+
Найкращий день: пн
```

Друга таблиця — `meal_table(orders)`. Рядки йдуть від найчастішого прийому їжі (`Counter.most_common()`), частка — через формат `f"{share:.0%}"` (0.45 → `45%`), а смужка — це просто рядок, помножений на число: `"█" * round(share * 20)`. Графік без жодної бібліотеки.

## Колір у консолі: ANSI-коди

У терміналі рядок найкращого дня — **зелений**, найгіршого — **червоний**. Для цього не потрібна жодна бібліотека: колір — це спецсимволи прямо в рядку, які термінал не друкує, а виконує як команду.

```python
GREEN = "\033[32m"   # \033 — символ Escape, [32m — «зелений текст»
RED   = "\033[31m"
BOLD  = "\033[1m"
RESET = "\033[0m"    # повернути звичайний вигляд — інакше пофарбується все далі

print(f"Найкращий день: {GREEN}{BOLD}пт{RESET}")
```

У `reports/report.py` це загорнуто у функцію `paint(text, *codes)`: `paint("пт", GREEN, BOLD)`. `report_table(orders, color=True)` фарбує **кожну клітинку** рядка окремо — тоді PrettyTable правильно рахує ширину стовпців (коди не займають місця на екрані).

### Коли колір вимикається: `sys.stdout.isatty()`

ANSI-коди — це звичайні символи. Якщо вивід іде не в термінал, вони стають сміттям:

```bash
python main.py 2024 8 > report.txt     # у файлі було б: ←[32m←[1mпт←[0m
```

Тому `print_report` питає `sys.stdout.isatty()` — «чи вивід іде в термінал (tty)?»:

| Куди йде вивід | `isatty()` | Колір |
|---|---|---|
| `python main.py 2024 8` у терміналі | `True` | так |
| `python main.py 2024 8 > report.txt` | `False` | ні |
| тести (`redirect_stdout` у `StringIO`) | `False` | ні |

Параметр `color` можна задати й вручну: `print_report(orders, color=False)`. Тести перевіряють обидва випадки: з `color=True` рядки пофарбовані, а рамка таблиці, якщо прибрати коди, збігається з нефарбованою; у звіті `main.main(...)` під `redirect_stdout` кодів немає.

> **Windows.** Windows Terminal, PowerShell 7 і термінал PyCharm розуміють ANSI. Старе вікно `cmd.exe` може показати коди як `←[32m`; найпростіше — відкрити Windows Terminal.
>
> **Що далі.** Бібліотеки `colorama`, `termcolor` і `rich` (`pip install rich`) роблять те саме зручніше; `rich` уміє ще й кольорові таблиці, рамки та прогрес-бари. Але під капотом у всіх — ті самі ANSI-коди.

## Що показати на занятті

1. `python main.py 2024 7` і `python main.py` без аргументів — підказка з `main()`.
2. Перенести тестовий `print_report(...)` у `reports/report.py` з-під `if __name__ == "__main__":` на верхній рівень і знову запустити `main.py`: звіт по 244 чеках seaborn надрукується перед справжнім (і `main.py` раптом вимагатиме seaborn).
3. Створити поруч `calendar.py` з одним рядком і запустити `main.py`: `AttributeError: module 'calendar' has no attribute 'monthrange'`. Видалити файл і теку `__pycache__`.
4. Запустити `python main.py 2024 7` у середовищі без `prettytable` — `ModuleNotFoundError`; `pip install -r requirements.txt` — і звіт виходить таблицею. Стандартна бібліотека є завжди, сторонні пакети — лише після встановлення.
5. `python main.py 2024 8` — найкращий день зеленим; потім `python main.py 2024 8 > report.txt` і відкрити файл: кольору немає, бо `isatty()` дав `False`. Показати `print("\033[32mпривіт\033[0m")` прямо в консолі Python.
6. `python main.py 2024 липень` — `ValueError`: місток до уроку 14.
