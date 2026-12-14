# Патерн 1: Callback (Зворотний виклик)

> **Рівень:** Beginner → Intermediate
> **Урок:** 19 — Functions as First-Class Objects
> **Модуль:** Module 2 — Python Intermediate

---

> 🧭 **Цей файл — не визначення. Це подорож.**
> Ти сам відкриєш патерн Callback через реальну проблему.

---

## 🔴 Крок 1 — Проблема

Є функція, яка обробляє дані:

```python
def process_data(data: int) -> None:
    """Подвоює число і друкує результат.

    Args:
        data: вхідне число.
    """
    result = data * 2
    print(f"Результат: {result}")
```

Все працює. Але приходить нове завдання:

> «Іноді треба друкувати результат. Іноді — зберігати у файл. Іноді — відправляти в API.»

---

❓ **Питання до тебе:**
Як би ти це вирішив? Подумай хвилину перед тим, як читати далі.

---

## 🟡 Крок 2 — Наївне рішення

Перше, що спадає на думку — додати параметр `mode`:

```python
def process_data(data: int, mode: str) -> None:
    """Подвоює число і робить з результатом те, що каже mode.

    Args:
        data: вхідне число.
        mode: "print", "save" або "api" — і кожен новий варіант = ще один elif.
    """
    result = data * 2

    if mode == "print":
        print(f"Результат: {result}")
    elif mode == "save":
        save_to_file(result)
    elif mode == "api":
        send_to_api(result)
```

Виглядає логічно. Але подивись уважніше.

---

❓ **Питання:**
Що станеться, коли з'явиться четвертий варіант? П'ятий? Десятий?

> Відповідь: функція буде рости нескінченно. Кожне нове завдання — ще один `elif`. Функція, яка мала обробляти дані, перетворюється на монстра, що знає все про всі можливі виходи.

---

## 🔴 Крок 3 — Три причини, чому це погано

```
❌ Функція порушує SRP (Single Responsibility Principle)
   → вона і обробляє дані, і вирішує що з ними робити

❌ Функцію важко тестувати
   → щоб перевірити обробку, треба ще й мокати save_to_file і send_to_api

❌ Систему важко розширювати
   → кожне нове джерело даних потребує зміни self функції
```

---

❓ **Питання:**
Яка саме частина функції є «чужою»? Що вона робить таке, що не є її справою?

> Відповідь: рядки з `print`, `save_to_file`, `send_to_api` — це **не обробка даних**. Це **реакція на результат**. `process_data` не повинна знати про це нічого.

---

## 💡 Крок 4 — Ідея: винести «що робити» назовні

Якщо функція не повинна знати, що робити з результатом — хай **хтось інший це скаже**.

```
Функція: «Я вмію обробляти дані. Але що робити з результатом — вирішуй ти.»
Викликач: «Окей, ось функція — виконай її, коли буде готово.»
```

---

❓ **Питання:**
Якщо функцію можна передати як аргумент (ти це вже знаєш з уроку 14) — як би виглядала нова сигнатура `process_data`?

---

## 🤯 Крок 5 — Злом: передаємо функцію

```python
from collections.abc import Callable


def handle_result(result: int) -> None:
    """Callback: друкує результат.

    Args:
        result: готовий результат обробки.
    """
    print(f"Результат: {result}")


# Передаємо функцію як аргумент — БЕЗ дужок!
def process_data(data: int, handler: Callable[[int], None]) -> None:
    """Подвоює число і віддає результат у handler.

    Args:
        data: вхідне число.
        handler: callback — функція, що приймає int і нічого не повертає;
            process_data викличе її, щойно результат буде готовий.
    """
    result = data * 2
    handler(result)      # викликаємо тоді, коли готово


process_data(10, handle_result)   # Результат: 20
```

Зупинись і перечитай рядок `handler(result)`.

`process_data` не знає, що таке `handle_result`. Вона знає лише одне: «є якась функція, і я маю викликати її з результатом». **Що саме вона зробить — не моя справа.**

**Тип callback-а** записують через `Callable`: `Callable[[int], None]` читається як «функція, що приймає один `int` і нічого не повертає». У квадратних дужках — типи аргументів, після коми — тип результату. Це і є контракт: підійде **будь-яка** функція з такою сигнатурою — `handle_result`, `save_result`, навіть `results.append`.

---

❓ **Питання:**
Хто тут знає **коли** викликати? А хто знає **що** робити?

> Відповідь:
> - `process_data` знає **коли** (коли обробка завершена)
> - `handle_result` знає **що** (надрукувати)
>
> Ці дві відповідальності тепер розділені.

---

🧩 **Мінівправа:**
Напиши дві функції-обробники: `save_result(result)` і `send_to_api(result)`. Викликай `process_data` тричі — з різними обробниками. Переконайся, що сама `process_data` не змінюється.

---

## 💥 Крок 6 — Назва

Функція, яку ти **передаєш** іншій функції, щоб та викликала її «потім» — це і є **callback**.

```
callback = "передзвони мені"
```

```
process_data → знає КОЛИ викликати
handler      → знає ЩО робити
```

Ти не вигадав нічого нового. Ти просто зрозумів, чому це патерн.

---

## 🍕 Крок 7 — Аналогія: замовлення піци

```
Ти замовляєш піцу і залишаєш номер телефону.

Ти (викликач)   → передаєш номер (callback)
Піцерія         → process_data (знає коли дзвонити)
Твій телефон    → handle_result (знає що робити коли подзвонять)

Піцерія не знає, що ти будеш робити коли зателефонують.
Їй байдуже. Її справа — приготувати піцу і натиснути кнопку дзвінка.
```

Саме так працює callback у коді.

---

## ⚠️ Крок 8 — Критична помилка початківців

Ось помилка, яку роблять усі хоча б раз:

```python
# ❌ НЕПРАВИЛЬНО — викликаємо функцію одразу!
process_data(10, handle_result())

# ✅ ПРАВИЛЬНО — передаємо об'єкт функції
process_data(10, handle_result)
```

Різниця між `handle_result` і `handle_result()`:

| Запис | Що це | Результат |
|---|---|---|
| `handle_result` | Сам об'єкт функції | Передається як аргумент |
| `handle_result()` | Виклик функції прямо зараз | Передається **результат** (можливо `None`) |

---

❓ **Питання:**
Що станеться, якщо `handle_result()` повертає `None`, і `process_data` спробує викликати цей `None` як функцію?

> Відповідь: `TypeError: 'NoneType' object is not callable`. Python скаже, що `None` не можна викликати. (У нашому прикладі ти побачиш `TypeError` навіть раніше: `handle_result()` без аргументу падає з `missing 1 required positional argument` ще до того, як `process_data` почне роботу.) Редактор з анотаціями підкреслить обидві помилки ще до запуску: `None` — не `Callable[[int], None]`.

---

🧩 **Мінівправа-пастка:**
Запусти обидва варіанти і подивись на помилки. Запам'ятай відчуття від `TypeError` — ти зустрінеш цю помилку в реальному коді.

---

## ⚙️ Крок 9 — Реальний патерн: Success / Error

У реальних системах обробка може завершитись успіхом або помилкою. Callback можна мати два:

```python
from collections.abc import Callable


def process_data(
    data: str,
    on_success: Callable[[int], None],
    on_error: Callable[[str], None],
) -> None:
    """Перетворює рядок (наприклад, з форми) на число, подвоює і віддає в один із двох каналів.

    Args:
        data: рядок з числом, наприклад "10".
        on_success: callback для результату.
        on_error: callback для тексту помилки.
    """
    try:
        result = int(data) * 2
    except ValueError as e:
        on_error(str(e))            # викликаємо, якщо щось пішло не так
    else:
        on_success(result)          # викликаємо, якщо все ок


def success(result: int) -> None:
    """Канал успіху: друкує результат."""
    print(f"✅ Успіх: {result}")


def error(msg: str) -> None:
    """Канал помилки: друкує текст помилки."""
    print(f"❌ Помилка: {msg}")


process_data("10", on_success=success, on_error=error)   # ✅ Успіх: 20
process_data("x", on_success=success, on_error=error)    # ❌ Помилка: invalid literal for int() with base 10: 'x'
```

Ловимо лише `ValueError` — очікувану помилку некоректних даних. Помилку **всередині** `on_success` (баг у callback-у) `try` не ховає: вона виконується в `else`, поза `try`.

`process_data` не знає, що робити з успіхом і помилкою. Вона знає лише **коли** щось трапилось — і делегує реакцію.

---

❓ **Питання:**
Яку перевагу дає цей підхід у порівнянні з `try/except` прямо у `process_data`?

> Відповідь: ти можеш підключати різні реакції без зміни `process_data`. У тестах — `on_success` зберігає результат у змінну. У production — відправляє в Slack. У логах — пише у файл. Один код, різна поведінка.

---

## 📐 Діаграма: Базовий Callback

```mermaid
flowchart TD
    Client["👤 Викликач\n(знає що треба зробити)"]
    Main["⚙️ process_data(data, handler)\n(знає коли викликати)"]
    CB["🔧 handler(result)\n(знає як реагувати)"]
    Result["✅ Готово"]

    Client -->|"передає функцію як аргумент"| Main
    Main -->|"handler(result) — коли готово"| CB
    CB --> Result

    style Client fill:#3498db,color:#fff
    style Main fill:#2ecc71,color:#fff
    style CB fill:#e67e22,color:#fff
    style Result fill:#27ae60,color:#fff
```

---

## 📐 Діаграма: Success / Error розгалуження

```mermaid
flowchart TD
    Input["📥 process_data(data, on_success, on_error)"]
    Try{"Обробка\nуспішна?"}
    S["✅ on_success(result)"]
    E["❌ on_error(message)"]
    End["🏁 Done"]

    Input --> Try
    Try -->|"так"| S --> End
    Try -->|"ні"| E --> End

    style Try fill:#f39c12,color:#fff
    style S fill:#27ae60,color:#fff
    style E fill:#e74c3c,color:#fff
```

---

## 📐 Діаграма: Event-driven (GUI / Web)

```mermaid
sequenceDiagram
    participant Dev as 👨‍💻 Developer
    participant Sys as 🖥️ Framework / System
    participant CB as 🔧 Callback

    Dev->>Sys: button.on_click(my_handler)
    Note over Sys: Зберігає посилання<br/>на функцію. Не викликає одразу.
    Note over Sys: ... пізніше, коли користувач клікнув ...
    Sys->>CB: my_handler(event)
    CB-->>Sys: result
```

---

## 🌍 Де це в реальному світі

Callback — один з найпоширеніших патернів у Python. Ти вже використовував його, не знаючи назви.

Усі приклади нижче — на тих самих даних:

```python
words: list[str] = ["banana", "fig", "apple", "date"]
```

У кожному рядку одна й та сама ідея: **ти передаєш функцію без дужок, а вбудована функція сама викликає її для кожного елемента**. Готова функція (`len`, `str.upper`), `lambda` чи твоя власна `def` — для неї все одно, аби це був callable.

### `sorted`, `min`, `max` — callback у `key=`: «за чим порівнювати»

```python
# len — це callback! sorted викликає len(word) для кожного елемента
sorted(words, key=len)                  # ['fig', 'date', 'apple', 'banana']

# lambda — анонімний callback: сортування за останньою літерою
sorted(words, key=lambda w: w[-1])      # ['banana', 'apple', 'date', 'fig']

# метод як callback: без key велика літера йде раніше за малу
sorted(["Banana", "apple", "Cherry"])                   # ['Banana', 'Cherry', 'apple']
sorted(["Banana", "apple", "Cherry"], key=str.lower)    # ['apple', 'Banana', 'Cherry']

# min і max приймають той самий key=
min(words, key=len), max(words, key=len)                # ('fig', 'banana')
```

Повертаються **самі слова**, а не довжини: callback лише каже, за чим порівнювати.

### `map` — callback, що **перетворює** кожен елемент

```python
list(map(len, words))                   # [6, 3, 5, 4]
list(map(str.upper, words))             # ['BANANA', 'FIG', 'APPLE', 'DATE']
list(map(lambda w: w[0], words))        # ['b', 'f', 'a', 'd']

# два списки → callback з двома параметрами
prices: list[int] = [100, 250, 80]
qty: list[int] = [2, 1, 5]
list(map(lambda p, q: p * q, prices, qty))   # [200, 250, 400]
```

### `filter` — callback-**предикат**: повертає так/ні, що лишити

```python
list(filter(lambda w: len(w) > 3, words))              # ['banana', 'apple', 'date']
list(filter(str.isdigit, ["12", "x", "7", ""]))        # ['12', '7']
list(filter(None, ["fig", "", None, "date", 0]))       # ['fig', 'date'] — None: лишити істинні
```

### `any`, `all` — предикат для кожного елемента, відповідь одна

```python
any(len(w) > 5 for w in words)          # True  — хоч одне слово довше за 5
all(w.islower() for w in words)         # True  — усі малими літерами
```

### `zip` — сам callback не приймає, але працює в парі з ними

```python
pairs: list[tuple[str, int]] = list(zip(words, map(len, words)))
# [('banana', 6), ('fig', 3), ('apple', 5), ('date', 4)]

sorted(pairs, key=lambda pair: pair[1], reverse=True)
# [('banana', 6), ('apple', 5), ('date', 4), ('fig', 3)]

dict(zip(words, map(len, words)))
# {'banana': 6, 'fig': 3, 'apple': 5, 'date': 4}

[w for w, n in zip(words, map(len, words)) if n % 2 == 0]   # ['banana', 'date']
```

### `functools.reduce` — callback, що **згортає** все в одне значення

```python
from functools import reduce

reduce(lambda acc, w: acc + len(w), words, 0)                       # 18 — сума довжин
reduce(lambda best, w: w if len(w) > len(best) else best, words)    # 'banana'
```

### `itertools` — ще кілька функцій, що приймають callback

```python
from itertools import groupby, takewhile, dropwhile

# groupby: key= — за чим групувати (дані спершу відсортуй тим самим ключем!)
for length, group in groupby(sorted(words, key=len), key=len):
    print(length, list(group))          # 3 ['fig'] / 4 ['date'] / 5 ['apple'] / 6 ['banana']

nums: list[int] = [3, 8, 12, 4, 20]
list(takewhile(lambda n: n < 10, nums))     # [3, 8] — бере, поки предикат True
list(dropwhile(lambda n: n < 10, nums))     # [12, 4, 20] — пропускає, поки True
```

### Готові callback-и замість `lambda`: `operator` і `partial`

```python
from operator import itemgetter
from functools import partial

sorted(pairs, key=itemgetter(1))        # те саме, що key=lambda pair: pair[1]
# [('fig', 3), ('date', 4), ('apple', 5), ('banana', 6)]


def longer_than(limit: int, word: str) -> bool:
    """Предикат: чи слово довше за limit літер.

    Args:
        limit: межа довжини.
        word: слово для перевірки.

    Returns:
        True, якщо len(word) > limit.

    Examples:
        >>> longer_than(4, "apple")
        True
    """
    return len(word) > limit

# partial налаштовує функцію двох аргументів під callback одного аргументу
list(filter(partial(longer_than, 4), words))    # ['banana', 'apple']
```

### Шпаргалка: що робить callback у кожній функції

| Функція | Роль callback | Скільки аргументів отримує callback | Що повертає функція |
|---|---|---|---|
| `sorted` / `min` / `max` | `key=` — за чим порівнювати | 1 | список / один елемент |
| `map(f, a, b…)` | перетворити кожен елемент | стільки, скільки послідовностей | ледачий ітератор |
| `filter(f, a)` | предикат: лишити чи ні | 1 | ледачий ітератор |
| `any` / `all` | предикат (через генератор) | — | `True` / `False` |
| `reduce(f, a, поч)` | згорнути: накопичене + наступний | 2 | одне значення |
| `groupby(a, key=f)` | за чим групувати | 1 | пари (ключ, група) |
| `takewhile` / `dropwhile` | предикат: доки брати / пропускати | 1 | ледачий ітератор |

### Callback серед інших ідей функціонального програмування

Callback — лише перший крок. Ті самі «функції як значення» тримають і решту патернів уроку:

| Ідея | Як пов'язана з callback | Приклад |
|---|---|---|
| Функція вищого порядку | приймає callback (`sorted`, `map`) або повертає функцію | `sorted(words, key=len)` |
| Фабрика + замикання ([патерн 2](pattern_02_factory.md)) | **створює** callback з налаштуванням | `map(make_multiplier(2), data)` |
| `partial` | налаштовує готову функцію під callback з одним аргументом | `filter(partial(longer_than, 4), words)` |
| Декоратор ([патерн 3](pattern_03_decorator.md)) | **обгортає** функцію, щоб додати поведінку | `@requires_admin` |
| Конвеєр і композиція ([патерн 4](pattern_04_pipeline.md)) | список callback-ів, вихід одного — вхід наступного | `for step in steps: value = step(value)` |
| Чисті функції ([патерн 5](pattern_05_pure_functions.md)) | найкращі callback-и — без побічних ефектів: їх безпечно викликати будь-коли й скільки завгодно | `key=len` |
| Декларативність | кажеш *що* (`filter(предикат, дані)`), а не *як* (цикл, `append`) | `list(filter(str.isdigit, items))` |

### Pandas `.apply()`

```python
import pandas as pd

df = pd.DataFrame({"price": [100, 250, 80]})

# apply передає кожне значення у callback-функцію
df["discounted"] = df["price"].apply(lambda x: x * 0.9)
```

### GUI / Tkinter

```python
import tkinter as tk

def on_click() -> None:
    """Callback кнопки: Tkinter викличе його без аргументів після натискання."""
    print("Кнопку натиснуто!")

button = tk.Button(text="Click me", command=on_click)  # on_click — callback
# button не викликає on_click зараз — тільки коли користувач натисне
```

### asyncio / Celery

```python
# Celery: виконай задачу add і, коли вона завершиться, виклич іншу задачу-callback
add.apply_async((4, 6), link=notify_user.s(), link_error=log_error.s())

# asyncio: callback спрацює, коли завдання завершиться
task = asyncio.create_task(fetch_order(42))
task.add_done_callback(lambda t: print("готово:", t.result()))
```

---

## 🏗️ Крок 10 — Архітектурна ідея

Callback — це не просто «передача функції». Це **архітектурний принцип**:

```
Core Logic   → не знає деталей реакції
Callbacks    → підключають конкретну поведінку
```

Це основа двох великих ідей:

| Принцип | Що означає |
|---|---|
| **Extensibility** | Додаєш нову поведінку без зміни існуючого коду |
| **Dependency Inversion** | Модуль залежить від абстракції (функція), а не від конкретики (print/save/api) |

Саме тому всі фреймворки використовують callbacks: вони не можуть знати, що **твій** код хоче зробити з результатом. Тому вони залишають «гачок» — місце, куди ти передаєш свою функцію.

---

## 🧩 Фінальне завдання

Напиши функцію `process_number(n, callback)` і три callback-функції:

```python
from collections.abc import Callable


def process_number(n: int, callback: Callable[[int], None]) -> None:
    """Обчислює щось з n і передає результат у callback.

    Args:
        n: вхідне число.
        callback: функція, що отримає результат.
    """
    # обчисли щось з n і передай у callback
    pass


def print_result(result: int) -> None:
    """Callback: виводить результат."""
    pass


def square_result(result: int) -> None:
    """Callback: виводить квадрат результату."""
    pass


def cube_result(result: int) -> None:
    """Callback: виводить куб результату."""
    pass
```

Виклич `process_number` тричі — з кожним callback. Переконайся, що `process_number` жодного разу не змінюється.

---

## 📋 Ключові правила

| Правило | Чому важливо |
|---|---|
| `handler` без дужок | Передаємо об'єкт, а не результат виклику |
| Callback знає **що** | Основна функція знає тільки **коли** |
| Один код — різна поведінка | Підмінюй callbacks без зміни логіки |
| `on_success` + `on_error` | Стандартний патерн для асинхронних операцій |
| Callbacks = «гачки» | Фреймворки залишають місця для твого коду |
