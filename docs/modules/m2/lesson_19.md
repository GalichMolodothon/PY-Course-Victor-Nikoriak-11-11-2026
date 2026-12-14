# Урок 19. Функції як об'єкти першого класу

Карантин 2020-го минув, а доставка лишилася. Система «Смачно + Таксі» з фінального проєкту модуля 1 працює щодня, і власниця щотижня просить щось нове. Нова команда `drivers`. Промокод `SUMMER10` на літо, `STUDENT15` для студентів, `NIGHT5` для нічних замовлень. Сортувати доставки то за вартістю, то за районом. Надсилати клієнтові SMS, коли водій виїхав, а тепер ще й у Telegram.

Кожне таке прохання в коді модуля 1 означає ще один `elif` в `app.py`, ще одну майже однакову функцію `apply_summer10`, ще один `if channel == "sms"`. Код росте не від нових ідей, а від копіювання.

Усе це розв'язує одна ідея, з якої починається модуль 2: **функція — це такий самий об'єкт, як число чи рядок**. Її можна покласти у змінну, у словник, передати в іншу функцію, повернути з функції. Декоратори з [уроку 10](../m1/lesson_10.md) вже спиралися на цю ідею — сьогодні розберемо її повністю.

**Що потрібно з попередніх уроків:** функції й `return` (урок 8), декоратори (урок 10), генератори (урок 11), словники й `Counter` (уроки 6, 13, 17), фінальний проєкт модуля 1 (урок 18).

**Після уроку ти зможеш:**

- зберігати функції в змінних, списках і словниках, будувати словник команд замість ланцюжка `if`;
- користуватися вбудованими функціями вищого порядку: `sorted` / `min` / `max` з `key=`, `map`, `filter`, `zip`, `any`, `all`, `functools.reduce` — і пояснювати, чому вони ліниві чи зупиняються рано;
- писати `lambda` і обирати між `map` / `filter` і comprehension;
- передавати функцію як аргумент власній функції — зворотні виклики (callback);
- створювати функції іншою функцією — фабрики й замикання, змінювати захоплену змінну через `nonlocal`; фіксувати аргументи через `functools.partial`;
- збирати конвеєр з функцій — для одного значення і лінивий для потоку даних — і пояснювати, чому його кроки мають бути чистими;
- кешувати чисті функції через `@lru_cache` і розводити успіх і помилку по двох callback-ах;
- відокремлювати чисте ядро обчислень від побічних ефектів на краях програми.

**Задача розділу.** Оформлення замовлення: промокод із реєстру, вартість доставки за районом і округлення — як конвеєр з функцій, а команди системи — як словник. Повний код — у розділі [«Практика»](#practice).

**Ноутбук заняття:** [Відкрити вправи в Colab](https://colab.research.google.com/github/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/note_lesson_19_functions_first_class_student.ipynb){ .md-button .md-button--primary } [Переглянути розв’язки](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/note_lesson_19_functions_first_class.ipynb){ .solutions-link }

## Пригадай

Дай відповідь подумки, нічого не запускаючи:

1. Що отримує на вхід і що повертає декоратор `require_role` з уроку 10?
2. Що робить `max(revenue, key=revenue.get)` з уроку 15?
3. Як `app.py` фінального проєкту вирішує, яку команду виконати?
4. Що буде, якщо вдруге пройти циклом по тому самому генератору з уроку 11?

??? success "Відповіді"

    1. Отримує функцію, повертає нову функцію-обгортку. Уже тоді функція була даними.
    2. Повертає ключ словника з найбільшим значенням: `max` викликає `revenue.get` для кожного ключа і порівнює результати.
    3. Ланцюжком `if command == "add-order" …`, `if command == "import" …` — по одному на кожну команду.
    4. Нічого: генератор вичерпаний, другий цикл не зробить жодного кроку.

## Функція — це об'єкт

Ім'я функції **без дужок** — це сама функція. **З дужками** — її виклик і результат:

```python
def fee_for(district):
    """Вартість доставки за районом."""
    return {"Поділ": 60, "Оболонь": 80}.get(district, 100)


print(type(fee_for))
print(fee_for.__name__)
print(fee_for("Поділ"))
```

```text
<class 'function'>
fee_for
60
```

`fee_for` — об'єкт типу `function` з іменем і докстрінгом, як `540` — об'єкт типу `int`. А раз це об'єкт, з ним можна робити те саме, що з будь-яким значенням. Покласти в іншу змінну:

```python
delivery_fee = fee_for
print(delivery_fee("Оболонь"), delivery_fee is fee_for)
```

```text
80 True
```

Нової функції не створилося: `delivery_fee` і `fee_for` — два ярлики одного об'єкта, як `b = a` для списку в уроці 3.

Покласти в список і пройти циклом:

```python
bills = [540.0, 320.0, 980.0]
for summary in [len, sum, max]:
    print(summary.__name__, summary(bills))
```

```text
len 3
sum 1840.0
max 980.0
```

Функції, які об'єкт мови дозволяє зберігати, передавати й повертати так само, як будь-яке значення, називають **об'єктами першого класу** (first-class objects). У Python функції саме такі.

## Вбудовані функції вищого порядку

Функцію, яка **приймає** або **повертає** іншу функцію, називають **функцією вищого порядку** (higher-order function). Ти вже користувався такою: `max(revenue, key=revenue.get)`.

У Python є готовий набір таких функцій, і з нього починається **функціональний підхід**. Замість циклу з порожнім списком, `append`, прапорцями й лічильниками ти кажеш, *що* зробити з даними: «відсортуй за ось цим», «застосуй до кожного», «залиш тих, для кого правда», «зшей два списки», «чи є хоч один». Як саме пройти по даних, вирішує Python.

| Інструмент | Що робить | Що повертає |
|---|---|---|
| `sorted` / `min` / `max` з `key=f` | порівнює елементи за `f(елемент)` | список / один елемент |
| `lambda x: вираз` | коротка функція без імені, щоб одразу її передати | функцію |
| `map(f, дані)` | обчислює `f(x)` для кожного `x` | ледачий ітератор |
| `filter(f, дані)` | лишає ті `x`, для яких `f(x)` істинне | ледачий ітератор |
| `zip(a, b, …)` | зшиває елементи з однаковим номером у кортежі | ледачий ітератор |
| `any(дані)` / `all(дані)` | чи істинний хоч один / кожен елемент | `True` / `False` |
| `functools.reduce(f, дані, поч)` | згортає дані в одне значення своєю операцією `f` | одне значення |

Спершу навчимося користуватися цими інструментами, а далі в уроці на тій самій ідеї побудуємо власні патерни: словник команд, callback, фабрику, конвеєр, декоратор — і принцип «чисте ядро, ефекти на краях».

Дані для всього розділу — доставки за зміну:

```python
from typing import NamedTuple


class Delivery(NamedTuple):
    order_id: int
    district: str
    fare: int
    driver: str


deliveries = [
    Delivery(1, "Оболонь", 230, "D-3"),
    Delivery(2, "Поділ", 180, "D-1"),
    Delivery(3, "Оболонь", 270, "D-3"),
    Delivery(4, "Печерськ", 150, "D-2"),
]

fares = [d.fare for d in deliveries]
districts = [d.district for d in deliveries]
```

### Функціональна парадигма: що змінюється в мисленні

**Задача:** скільки коштують усі дорогі доставки (від 200 грн), якщо до кожної додати збір 20 грн?

**Імперативно** (як у модулі 1) — описуємо *як*: лічильник, цикл, умова, зміна змінної на кожному кроці:

```python
expensive_sum = 0
for fare in fares:
    if fare >= 200:
        expensive_sum += fare + 20
print(expensive_sum)
```

```text
540
```

**Декларативно (функціонально)** — описуємо *що*: «відбери дорогі → додай збір → підсумуй». Жодна змінна не змінюється, кожна частина — окрема функція:

```python
print(sum(map(lambda fare: fare + 20, filter(lambda fare: fare >= 200, fares))))
print(sum(fare + 20 for fare in fares if fare >= 200))      # те саме, по-пайтонівськи
```

```text
540
540
```

Результат однаковий. Різниця в тому, **як думаєш**. Функціональна парадигма тримається на кількох ідеях, і кожну з них ми зустрінемо в уроці:

| Ідея | Що означає | Де в уроці |
|---|---|---|
| Функції — об'єкти першого класу | функцію можна покласти в змінну, список, словник, передати й повернути | «Функція — це об'єкт» |
| Функції вищого порядку | функція приймає або повертає іншу функцію | `key=`, `map`, `filter`, callback, фабрика |
| Декларативність | кажеш *що* зробити, а не *як*: без лічильників і `append` | цей розділ |
| Чисті функції | той самий вхід → той самий вихід, без побічних ефектів | «Кроки мають бути чистими», «Чисте ядро» |
| Незмінність | не змінюй дані — створи нові (`{**order, "total": ...}`) | конвеєр |
| Композиція | велика обробка = ланцюжок маленьких функцій | конвеєр, `pipe` |
| Часткове застосування | налаштувати функцію заздалегідь, решту аргументів дати потім | `partial` |
| Лінивість | обчислювати елемент лише тоді, коли він потрібен | `map`, `filter`, `zip`, лінивий конвеєр |

Python — **мультипарадигмова** мова: функціональний стиль беремо там, де він читається краще, а не скрізь. Comprehension зазвичай зрозуміліший за `map` + `lambda`; цикл `for` — за `reduce` зі складною `lambda`. Мета — не «без циклів будь-що», а маленькі функції, які легко перевірити й скласти докупи.

### key=: за чим порівнювати

**Задача:** відсортувати доставки від дешевшої до дорожчої. `sorted` уміє порівнювати числа й рядки, але не знає, як порівнювати доставки. Дамо йому **функцію-ключ**: «для кожної доставки обчисли ось це число — і порівнюй числа». Щоб побачити, коли `sorted` її викликає, функція друкує кожен свій виклик:

```python
def by_fare(delivery):
    print(f"  key(№{delivery.order_id}) -> {delivery.fare}")
    return delivery.fare


cheap_first = sorted(deliveries, key=by_fare)
print([d.order_id for d in cheap_first])
```

```text
  key(№1) -> 230
  key(№2) -> 180
  key(№3) -> 270
  key(№4) -> 150
[4, 2, 1, 3]
```

Що видно з друку:

- `key=by_fare` — **без дужок**: передаємо саму функцію, а викликає її `sorted`;
- ключ обчислюється **один раз для кожного елемента**, потім порівнюються ключі;
- повертаються **самі доставки**, а не ключі: ключ — лише правило порівняння;
- `min` і `max` приймають той самий `key=`: `max(deliveries, key=by_fare).order_id` дає `3`; `reverse=True` перевертає порядок.

`sorted` нічого не знає про доставки. Зміни `key` — зміниться порядок, а сам `sorted` той самий.

Ключ може повертати кортеж. Кортежі порівнюються поелементно: спершу район, у межах району — вартість:

```python
def by_district_then_fare(delivery):
    return (delivery.district, delivery.fare)


for d in sorted(deliveries, key=by_district_then_fare):
    print(d.district, d.fare)
```

```text
Оболонь 230
Оболонь 270
Печерськ 150
Поділ 180
```

!!! warning "Функція, а не її результат"
    `key=by_fare` — передаємо **функцію**. `key=by_fare(d)` — передали б **результат** одного виклику, число. `sorted` спробує викликати число як функцію й впаде з `TypeError: 'int' object is not callable`. Та сама пастка — `if word.isupper:` без дужок: це завжди правда, бо функція-об'єкт істинна.

### lambda: функція в один вираз

Писати `def by_fare` заради одного `sorted` — довго. **`lambda`** створює ту саму функцію прямо там, де вона потрібна:

```python
print([d.order_id for d in sorted(deliveries, key=lambda d: d.fare)])
print(min(deliveries, key=lambda d: d.fare).driver)

fare_of = lambda delivery: delivery.fare
print(type(fare_of).__name__, fare_of.__name__)
```

```text
[4, 2, 1, 3]
D-2
function <lambda>
```

Як читати `lambda`:

```text
lambda delivery: delivery.fare
       ────┬───  ──────┬──────
       параметри  вираз — його результат повертається автоматично
```

- Це звичайний об'єкт-функція (`function`), тільки без власного імені: `__name__` у всіх — `'<lambda>'`.
- Параметрів може бути скільки завгодно, зокрема зі значеннями за замовчуванням.
- Тіло — **рівно один вираз**: без `return`, `if`-інструкції, циклу чи присвоєння. Умовний **вираз** `A if умова else B` — можна.

Різні види параметрів — кожен окремим прикладом. Імена тут лише для того, щоб показати виклик; у реальному коді таку `lambda` одразу передають у `key=` чи `map`.

**Без параметрів.** Перед двокрапкою нічого; виклик — з порожніми дужками:

```python
no_args = lambda: 60
print(no_args())
```

```text
60
```

**Кілька параметрів** — через кому, як у `def`:

```python
add = lambda a, b: a + b
print(add(2, 3))
```

```text
5
```

**Значення за замовчуванням.** Не передали `fee` — береться 60; передали за іменем — береться передане:

```python
with_fee = lambda bill, fee=60: bill + fee
print(with_fee(500), with_fee(500, fee=90))
```

```text
560 590
```

**Умовний вираз** `A if умова else B` — це вираз, тому в `lambda` можна. Інструкцію `if …:` з двокрапкою — не можна:

```python
label = lambda fare: "дорого" if fare > 200 else "ок"
print([label(fare) for fare in fares])
```

```text
['дорого', 'ок', 'дорого', 'ок']
```

!!! tip "Коли lambda, а коли def"
    `lambda` — для короткої функції, яку **одразу передаєш**: `key=`, `map`, `filter`. Якщо хочеш дати їй ім'я (`fare_of = lambda ...`), пиши `def`: буде нормальне `__name__`, докстрінг і зрозумілий traceback. Так радить і [PEP 8](https://peps.python.org/pep-0008/#programming-recommendations). `lambda fare: return fare + 20` — `SyntaxError`, бо `return` — інструкція, а не вираз.

#### Ще про lambda: де вона трапляється в реальному коді

**Ключ-кортеж у `lambda`.** Район за абеткою, а в межах району — від **дорожчої**. Мінус перед числом перевертає порядок лише для цього поля (для рядка так не можна — там допоможе `reverse=True` або два сортування):

```python
for d in sorted(deliveries, key=lambda d: (d.district, -d.fare)):
    print(d.district, d.fare)
```

```text
Оболонь 270
Оболонь 230
Печерськ 150
Поділ 180
```

**`lambda` над словником.** Найприбутковіший район і рейтинг районів. `dict.items()` дає пари `(ключ, значення)`, тому `item[1]` — це сума:

```python
revenue = {"Оболонь": 500, "Поділ": 180, "Печерськ": 150}
print(max(revenue, key=lambda district: revenue[district]))      # те саме, що key=revenue.get
print(sorted(revenue.items(), key=lambda item: item[1], reverse=True))
```

```text
Оболонь
[('Оболонь', 500), ('Поділ', 180), ('Печерськ', 150)]
```

**`lambda` як значення словника.** Маленька таблиця правил: район → як рахувати доставку. Для невідомого району `.get` повертає правило за замовчуванням — теж `lambda`. Це словник команд з розділу нижче в мініатюрі:

```python
FEE_RULES = {
    "Поділ": lambda bill: bill + 60,
    "Оболонь": lambda bill: bill + 80,
    "Печерськ": lambda bill: bill + 90 if bill < 500 else bill,   # від 500 грн — доставка безкоштовна
}
default_rule = lambda bill: bill + 100

for district, bill in [("Поділ", 300), ("Печерськ", 600), ("Троєщина", 300)]:
    print(district, FEE_RULES.get(district, default_rule)(bill))
```

```text
Поділ 360
Печерськ 600
Троєщина 400
```

**Зайва `lambda`.** Якщо `lambda` лише передає свій аргумент іншій функції, передай саму функцію:

```python
print(list(map(lambda fare: str(fare), fares)))     # зайва обгортка
print(list(map(str, fares)))                        # те саме, коротше
print(sorted(districts, key=lambda name: len(name)) == sorted(districts, key=len))
```

```text
['230', '180', '270', '150']
['230', '180', '270', '150']
True
```

**`lambda` бере значення змінної в момент виклику, а не створення.** Спершу спрогнозуй, що надрукує:

```python
extra = 60
add_extra = lambda bill: bill + extra
extra = 100
print(add_extra(500))
```

??? question "Відповідь"
    `600`. Тіло `lambda` виконується лише під час виклику, і тоді `extra` вже `100`. Та сама причина, що й у пастці «функції в циклі» нижче. Зафіксувати значення **зараз** можна параметром за замовчуванням: `lambda bill, extra=extra: bill + extra` — або через `partial`.

**`lambda`, що повертає `lambda`** — фабрика в один рядок. Працює, але читається важко; фабрики через `def` — нижче, у розділі «Функція, що створює функції»:

```python
make_discount_l = lambda percent: lambda bill: bill * (100 - percent) / 100
summer10_l = make_discount_l(10)
print(summer10_l(540.0))
```

```text
486.0
```

**Спробуй сам.** `driver_totals = {"D-3": 500, "D-1": 180, "D-2": 150}`. Одним рядком кожне: (1) номери доставок, відсортованих за водієм, а в межах водія — від дешевшої; (2) пара `(водій, сума)` з найбільшою сумою; (3) **список** районів з `districts`, довших за 5 літер.

??? success "Розв'язок"
    ```python
    [d.order_id for d in sorted(deliveries, key=lambda d: (d.driver, d.fare))]   # [2, 4, 1, 3]
    max(driver_totals.items(), key=lambda item: item[1])                        # ('D-3', 500)
    list(filter(lambda name: len(name) > 5, districts))                         # ['Оболонь', 'Оболонь', 'Печерськ']
    ```

### map: застосувати функцію до кожного

**Задача:** до кожної вартості додати сервісний збір 20 грн. Звичний цикл і `map` дають той самий результат:

```python
with_fee = []
for fare in fares:
    with_fee.append(fare + 20)
print(with_fee)

print(list(map(lambda fare: fare + 20, fares)))
```

```text
[250, 200, 290, 170]
[250, 200, 290, 170]
```

`map(функція, дані)` викликає `функція(x)` для кожного `x` і віддає результати в тому самому порядку. Порожній список, цикл і `append` пише за тебе Python.

Але `map` повертає не список, а **ледачий ітератор** — як генератор з [уроку 11](../m1/lesson_11.md). Функція викликається лише тоді, коли просять наступний елемент:

```python
def add_service(fare):
    print(f"  add_service({fare})")
    return fare + 20


lazy = map(add_service, fares)
print("map створено:", type(lazy).__name__)
print("перший:", next(lazy))
print("решта:", list(lazy))
print("ще раз:", list(lazy))
```

```text
map створено: map
  add_service(230)
перший: 250
  add_service(180)
  add_service(270)
  add_service(150)
решта: [200, 290, 170]
ще раз: []
```

Коли `map` створено, `add_service` ще жодного разу не викликалась. `next` обчислив один елемент, `list` — усі, що лишились. Удруге — порожньо: ітератор вичерпаний. Потрібен результат кілька разів — збережи список: `with_fee = list(map(...))`.

`lambda` не обов'язкова: у `map` можна передати будь-яку готову функцію — вбудовану, свою або метод класу (`str.upper` — функція, яка приймає рядок):

```python
print(list(map(str.upper, districts)))
print(list(map(len, districts)))
print(list(map(fee_for, districts)))
print(" + ".join(map(str, fares)), "=", sum(fares))
```

```text
['ОБОЛОНЬ', 'ПОДІЛ', 'ОБОЛОНЬ', 'ПЕЧЕРСЬК']
[7, 5, 7, 8]
[80, 60, 80, 100]
230 + 180 + 270 + 150 = 830
```

`map` може взяти **кілька** послідовностей — тоді функція отримує по елементу з кожної: `f(a[0], b[0])`, `f(a[1], b[1])`, … і зупиняється на **найкоротшій**:

```python
tips = [20, 0, 30]
print(list(map(lambda fare, tip: fare + tip, fares, tips)))
print(list(map(max, [1, 5, 3], [4, 2, 6])))
```

```text
[250, 180, 300]
[4, 5, 6]
```

Вартостей чотири, чайових три — четверта вартість мовчки пропала.

### filter: лишити тільки потрібні

**Задача:** відібрати доставки від 200 грн. `filter(функція, дані)` викликає функцію для кожного елемента і **лишає сам елемент**, якщо результат істинний. Таку функцію («так/ні») називають **предикатом**:

```python
print(list(filter(lambda fare: fare >= 200, fares)))

expensive = filter(lambda d: d.fare >= 200, deliveries)
print([d.order_id for d in expensive])
```

```text
[230, 270]
[1, 3]
```

Різниця з `map`: `map` **перетворює** кожен елемент (результатів стільки ж), `filter` елементи **не змінює**, а відкидає частину (результатів стільки ж або менше). Теж ледачий.

Предикат може повертати не лише `True`/`False` — `filter` дивиться на [істинність](https://docs.python.org/3/library/stdtypes.html#truth-value-testing). `filter(None, дані)` лишає просто істинні елементи:

```python
comments = ["без цибулі", "", "дзвонити в домофон", "", "   "]
print(list(filter(None, comments)))
print(list(filter(str.strip, comments)))
```

```text
['без цибулі', 'дзвонити в домофон', '   ']
['без цибулі', 'дзвонити в домофон']
```

Рядок із пробілів не порожній, отже істинний — `filter(None, …)` його лишає. `"   ".strip()` дає `""`, а це хиба — `filter(str.strip, …)` відкидає.

### map і filter чи comprehension?

Те саме вміє list comprehension з [уроку 6](../m1/lesson_06.md). «Збір 20 грн тільки для доставок від 200»:

```python
r1 = list(map(lambda fare: fare + 20, filter(lambda fare: fare >= 200, fares)))
r2 = [fare + 20 for fare in fares if fare >= 200]
print(r1, r2, r1 == r2)
```

```text
[250, 290] [250, 290] True
```

Comprehension читається зліва направо, а `map(..., filter(...))` — зсередини назовні.

| Ситуація | Пиши |
|---|---|
| вираз пишеш прямо тут (`fare + 20`, `d.fare >= 200`) | comprehension |
| функція **вже є** й має ім'я | `map(str.upper, districts)`, `filter(str.strip, comments)` |
| потрібна лінивість | `map` / `filter` або генераторний вираз `(fare + 20 for fare in fares)` |
| коротка функція для `key=` | `lambda` |

### zip: зшити кілька списків

**Задача:** номери замовлень, водії й оцінки клієнтів прийшли трьома окремими списками. `zip(a, b, …)` бере по одному елементу з кожної послідовності з **однаковим номером** і складає їх у кортеж. Теж ледачий ітератор:

```python
order_ids = [1, 2, 3, 4]
drivers = ["D-3", "D-1", "D-3", "D-2"]
ratings = [5, 4, 5]

print(list(zip(order_ids, drivers)))

for order_id, driver, rating in zip(order_ids, drivers, ratings):
    print(f"№{order_id}: {driver}, оцінка {rating}")
```

```text
[(1, 'D-3'), (2, 'D-1'), (3, 'D-3'), (4, 'D-2')]
№1: D-3, оцінка 5
№2: D-1, оцінка 4
№3: D-3, оцінка 5
```

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;

    A["order_ids<br>1 · 2 · 3 · 4"] --> Z["zip"]
    B["drivers<br>D-3 · D-1 · D-3 · D-2"] --> Z
    C["ratings<br>5 · 4 · 5"] --> Z
    Z --> R["(1, 'D-3', 5)<br>(2, 'D-1', 4)<br>(3, 'D-3', 5)"]
    Z -.-> X["№4 — немає оцінки,<br>мовчки відкинуто"]

    class A,B,C,Z step
    class R success
    class X error
```

!!! warning "zip зупиняється на найкоротшій"
    Замовлення №4 зникло без жодної помилки: оцінок лише три. Якщо довжини мусять збігатися, додай `strict=True` (Python 3.10+):

    ```python
    list(zip(order_ids, ratings, strict=True))
    ```

    ```text
    ValueError: zip() argument 2 is shorter than argument 1
    ```

Три часті прийоми з `zip`:

```python
# 1. Словник з двох списків: ключі + значення
print(dict(zip(["Поділ", "Оболонь", "Печерськ"], [60, 80, 90])))

# 2. Сусідні пари: на скільки змінилась вартість від доставки до доставки
print([b - a for a, b in zip(fares, fares[1:])])

# 3. Розпакувати назад: zip(*рядки) перетворює рядки на стовпці
rows = [(1, "D-3"), (2, "D-1"), (3, "D-3")]
ids, names = zip(*rows)
print(ids, names)
```

```text
{'Поділ': 60, 'Оболонь': 80, 'Печерськ': 90}
[-50, 90, -120]
(1, 2, 3) ('D-3', 'D-1', 'D-3')
```

У третьому прийомі `*rows` розпаковує список в окремі аргументи, як `*args` з [уроку 8](../m1/lesson_08.md): `zip((1, "D-3"), (2, "D-1"), (3, "D-3"))`. Перші елементи → `(1, 2, 3)`, другі → `('D-3', 'D-1', 'D-3')`.

#### Ще про zip

**Пастка: `dict(zip(...))` з повторами.** Районів у `districts` чотири. Скільки ключів буде в словнику?

```python
print(dict(zip(districts, fares)))
```

```text
{'Оболонь': 270, 'Поділ': 180, 'Печерськ': 150}
```

Три: `Оболонь` трапляється двічі, і друга пара **перезаписує** першу (`270` замість `230`). `dict(zip(...))` годиться лише для унікальних ключів. Якщо треба зібрати всі значення — накопичуй:

```python
revenue_by_district = {}
for district, fare in zip(districts, fares):
    revenue_by_district[district] = revenue_by_district.get(district, 0) + fare
print(revenue_by_district)
```

```text
{'Оболонь': 500, 'Поділ': 180, 'Печерськ': 150}
```

**План і факт.** `zip` + comprehension з умовою: які замовлення доїхали пізніше, ніж обіцяли, і на скільки хвилин відхилення:

```python
planned = [30, 25, 40, 20]      # хвилин за планом
actual = [28, 35, 41, 20]       # хвилин фактично

late = [order_id for order_id, plan, fact in zip(order_ids, planned, actual) if fact > plan]
print(late)
print([fact - plan for plan, fact in zip(planned, actual)])
```

```text
[2, 3]
[-2, 10, 1, 0]
```

**`enumerate` — це `zip` з лічильником.** Місце в рейтингу доставок від найдорожчої:

```python
for place, d in enumerate(sorted(deliveries, key=lambda d: d.fare, reverse=True), start=1):
    print(place, d.order_id, d.fare)

print(list(enumerate(["D-3", "D-1"], start=1)) == list(zip(range(1, 3), ["D-3", "D-1"])))
```

```text
1 3 270
2 1 230
3 2 180
4 4 150
True
```

**Коли різна довжина — норма.** Оцінку ставлять не всі клієнти. `itertools.zip_longest` не обрізає, а доповнює коротший список значенням `fillvalue`:

```python
from itertools import zip_longest

for order_id, rating in zip_longest(order_ids, ratings, fillvalue="немає оцінки"):
    print(order_id, rating)
```

```text
1 5
2 4
3 5
4 немає оцінки
```

| Що потрібно | Інструмент |
|---|---|
| Пройтися кількома списками разом | `zip(a, b)` |
| Довжини **мусять** збігатися | `zip(a, b, strict=True)` → `ValueError` |
| Різна довжина — норма, нічого не губити | `itertools.zip_longest(a, b, fillvalue=...)` |
| Номер разом з елементом | `enumerate(items, start=1)` |
| Рядки → стовпці | `zip(*rows)` |

**Спробуй сам.** `driver_names = ["Іра", "Тарас", "Оксана"]`, `callsigns = ["D-1", "D-2", "D-3"]`, `shift_hours = [8, 6, 10]`. Побудуй: (1) словник «позивний → ім'я»; (2) позивні водіїв зі зміною довшою за 8 годин; (3) рядки `"1. Іра (D-1)"`, `"2. Тарас (D-2)"`, ….

??? success "Розв'язок"
    ```python
    dict(zip(callsigns, driver_names))                        # {'D-1': 'Іра', 'D-2': 'Тарас', 'D-3': 'Оксана'}
    [c for c, hours in zip(callsigns, shift_hours) if hours > 8]   # ['D-3']
    [f"{place}. {name} ({c})"
     for place, (name, c) in enumerate(zip(driver_names, callsigns), start=1)]
    # ['1. Іра (D-1)', '2. Тарас (D-2)', '3. Оксана (D-3)']
    ```

### any і all: питання «так/ні» до всієї послідовності

**Задача:** чи є хоч одна доставка на Поділ? Чи всі доставки дорожчі за 100 грн?

- `any(дані)` — `True`, якщо **хоч один** елемент істинний;
- `all(дані)` — `True`, якщо **кожен** елемент істинний.

Усередину зазвичай пишуть генераторний вираз — без зайвих дужок:

```python
print(any(d.district == "Поділ" for d in deliveries))
print(all(d.fare > 100 for d in deliveries))
print(all(d.fare > 200 for d in deliveries))
```

```text
True
True
False
```

`any` — це згорнутий цикл «шукай, доки не знайдеш»:

```python
def has_district(deliveries, district):
    for d in deliveries:
        if d.district == district:
            return True
    return False
```

І, як цей цикл, `any` та `all` зупиняються, щойно відповідь відома, — **скорочене обчислення** (short-circuit):

```python
def is_expensive(fare):
    print(f"  перевіряю {fare}")
    return fare > 200


print("any:", any(is_expensive(f) for f in fares))
print("all:", all(is_expensive(f) for f in fares))
print("any зі списком:", any([is_expensive(f) for f in fares]))
```

```text
  перевіряю 230
any: True
  перевіряю 230
  перевіряю 180
all: False
  перевіряю 230
  перевіряю 180
  перевіряю 270
  перевіряю 150
any зі списком: True
```

`any` перевірив одну вартість: 230 > 200 — відповідь «так» уже відома. `all` — дві: 180 не більше за 200. А з квадратними дужками спершу будується **увесь** список, і скорочення втрачено — пиши без `[ ]`.

!!! warning "Порожні дані: all([]) — це True"
    ```python
    print(any([]), all([]))

    shift = []
    print(all(d.fare > 0 for d in shift))
    print(bool(shift) and all(d.fare > 0 for d in shift))
    ```

    ```text
    False True
    True
    False
    ```

    `all([])` — немає жодного **хибного** елемента, тому «всі» формально правда. Перевірка `all(...)` на порожніх даних завжди проходить. Якщо порожні дані — теж помилка, перевір це окремо: `shift and all(...)`.

### reduce: згорнути послідовність в одне значення

`sum`, `max`, `any`, `all` — **згортки** (reductions): з багатьох значень роблять одне. Кожна знає лише свою операцію. Загальну згортку для **будь-якої** операції дає `functools.reduce(функція, дані, початкове)`. Функція отримує два аргументи — **накопичене** значення й **наступний** елемент — і повертає нове накопичене:

```python
from functools import reduce


def add_logged(total, fare):
    print(f"  {total} + {fare} = {total + fare}")
    return total + fare


print(reduce(add_logged, fares))
```

```text
  230 + 180 = 410
  410 + 270 = 680
  680 + 150 = 830
830
```

```text
reduce(f, [a, b, c, d])  ==  f(f(f(a, b), c), d)
```

Без початкового значення накопиченим стає перший елемент. З порожніми даними це ламається:

```python
print(reduce(lambda total, fare: total + fare, [], 0))
reduce(lambda total, fare: total + fare, [])
```

```text
0
TypeError: reduce() of empty iterable with no initial value
```

!!! tip "Коли reduce"
    Для суми, максимуму, «хоч один», «всі» є готові `sum`, `max`, `any`, `all` — вони читаються краще. `reduce` — коли операція своя: наприклад, прогнати ціну крізь список функцій-кроків (розділ [«Конвеєр»](#pipeline)). Якщо дані можуть бути порожні — **завжди** давай початкове значення.

**Перевір себе.** Запиши кожен пункт одним рядком без циклу з `append`: список вартостей зі збором 20 грн; номери доставок на Оболонь; рядки `"№1 D-3"`, `"№2 D-1"`, …; чи є доставка дешевша за 160 грн; водій найдорожчої доставки.

??? success "Відповідь"

    ```python
    list(map(lambda fare: fare + 20, fares))                  # [250, 200, 290, 170]
    [d.order_id for d in deliveries if d.district == "Оболонь"]  # [1, 3]
    [f"№{i} {driver}" for i, driver in zip(order_ids, drivers)]  # ['№1 D-3', ...]
    any(fare < 160 for fare in fares)                          # True
    max(deliveries, key=lambda d: d.fare).driver               # 'D-3'
    ```

## Патерни функціональної архітектури

Досі функцію приймали вбудовані `sorted`, `map`, `filter`, `reduce`. Далі — **власні** функції, що зберігають, приймають і повертають функції. Разом вони дають **функціональну архітектуру**: програма — це композиція функцій, які **перетворюють дані**, а не постійно змінюють спільний стан.

| Патерн | Проблема сервісу | Ідея |
|---|---|---|
| Словник команд | `run` росте ланцюжком `if` | функції — значення словника |
| Callback | `dispatch` не має знати, SMS чи Telegram | «коли» вирішує функція, «що» — той, хто викликає |
| Фабрика + замикання | функції-близнюки `apply_summer10`, `apply_student15` | функція створює функцію, а та пам'ятає параметри |
| Конвеєр | ціна проходить кілька кроків | список функцій, вихід кроку — вхід наступного |
| `partial`, каррінг | фабрика заради одного зафіксованого аргументу | `partial(discount, 10)` — готова фабрика |
| Композиція | потрібна одна функція з кількох кроків | `pipe(f, g, h)` повертає функцію |
| `partial` у конвеєрі | кроку потрібен довідник, а конвеєр дає лише `order` | `partial(apply_promo, promos=PROMOS)` — впровадження залежностей |
| Лінивий конвеєр | мільйон доставок не влазить у списки | генератори, `map`, `filter` — по одному елементу |
| Декоратор | додати лог чи перевірку, не змінюючи функцію | функція-обгортка з фабрики |
| Мемоїзація | повільний сервіс карт питають про той самий район | `@lru_cache` пам'ятає результати чистої функції |
| `on_success` / `on_error` | обробка помилок дублюється в кожному місці виклику | два callback-и: канал успіху й канал помилки |
| Чисте ядро | розрахунки змішані з `print` і SMS | обчислення — чисті функції, ефекти — на краях |

## Словник команд замість ланцюжка if

У фінальному проєкті `app.py` вибирав команду ланцюжком `if`. Кожна нова команда — ще одна гілка, і функція `run` росте без кінця. Але якщо функції — дані, то «яку функцію викликати для якої команди» — це просто **словник**:

```python
def cmd_report(orders):
    return f"Замовлень: {len(orders)}, виторг: {sum(orders):.2f} грн"


def cmd_top(orders):
    return f"Найбільший чек: {max(orders):.2f} грн"


COMMANDS = {
    "report": cmd_report,
    "top": cmd_top,
}


def run(command, orders):
    handler = COMMANDS.get(command)
    if handler is None:
        return f"Помилка: невідома команда {command}. Є: {', '.join(COMMANDS)}"
    return handler(orders)


orders = [540.0, 320.0, 980.0]
print(run("report", orders))
print(run("top", orders))
print(run("fly", orders))
```

```text
Замовлень: 3, виторг: 1840.00 грн
Найбільший чек: 980.00 грн
Помилка: невідома команда fly. Є: report, top
```

Нова команда — нова функція і **один рядок** у словнику. `run` не змінюється. Такий словник називають **таблицею диспетчеризації** (dispatch table). Бонус: список доступних команд для підказки береться з того самого словника й ніколи не застаріє.

## Callback: що робити, вирішує той, хто викликає

`sorted` і `map` отримують функцію і викликають її самі. Так само може робити й наша функція.

Водій виїхав — клієнта треба повідомити. Як саме — SMS, Telegram чи просто запис у журнал — функція доставки знати не повинна. Вона отримує функцію повідомлення аргументом і **викликає її у потрібний момент**. Таку функцію називають **зворотним викликом** (callback):

```python
def dispatch(delivery, notify):
    """Відправляє водія і повідомляє клієнта через notify(текст)."""
    notify(f"Замовлення №{delivery.order_id}: водій {delivery.driver} виїхав, {delivery.fare} грн")


def notify_sms(text):
    print("SMS:", text)


def notify_telegram(text):
    print("Telegram:", text)


dispatch(deliveries[0], notify_sms)
dispatch(deliveries[1], notify_telegram)
```

```text
SMS: Замовлення №1: водій D-3 виїхав, 230 грн
Telegram: Замовлення №2: водій D-1 виїхав, 180 грн
```

Новий канал — нова функція, `dispatch` не змінюється. А в тестах замість справжнього SMS можна передати `sent.append` і перевірити, що саме пішло б клієнтові:

```python
sent = []
dispatch(deliveries[2], sent.append)
print(sent)
```

```text
['Замовлення №3: водій D-3 виїхав, 270 грн']
```

`sent.append` — теж функція: метод конкретного списку. Передаємо його без дужок, і `dispatch` викликає його як будь-який інший `notify`.

### Callback у вбудованих функціях

Ти вже користувався callback-ами, не знаючи назви: кожна функція з `key=`, `map`, `filter` отримує функцію і **сама** викликає її для кожного елемента. Готова функція (`len`, `str.upper`), `lambda` чи твоя `def` — для неї все одно, аби це був callable. Усі приклади — на тих самих даних:

```python
words = ["banana", "fig", "apple", "date"]
```

**`sorted`, `min`, `max` — callback у `key=`: «за чим порівнювати».** Повертаються самі слова, а не довжини:

```python
sorted(words, key=len)                  # ['fig', 'date', 'apple', 'banana']
sorted(words, key=lambda w: w[-1])      # ['banana', 'apple', 'date', 'fig'] — за останньою літерою
sorted(["Banana", "apple", "Cherry"])                   # ['Banana', 'Cherry', 'apple']
sorted(["Banana", "apple", "Cherry"], key=str.lower)    # ['apple', 'Banana', 'Cherry']
min(words, key=len), max(words, key=len)                # ('fig', 'banana')
```

**`map` — callback, що перетворює кожен елемент:**

```python
list(map(len, words))                   # [6, 3, 5, 4]
list(map(str.upper, words))             # ['BANANA', 'FIG', 'APPLE', 'DATE']
list(map(lambda w: w[0], words))        # ['b', 'f', 'a', 'd']
list(map(lambda p, q: p * q, [100, 250, 80], [2, 1, 5]))   # [200, 250, 400] — два списки, два параметри
```

**`filter` — callback-предикат: що лишити.** `None` замість функції — лишити істинні:

```python
list(filter(lambda w: len(w) > 3, words))              # ['banana', 'apple', 'date']
list(filter(str.isdigit, ["12", "x", "7", ""]))        # ['12', '7']
list(filter(None, ["fig", "", None, "date", 0]))       # ['fig', 'date']
```

**`any`, `all` — предикат для кожного елемента, відповідь одна:**

```python
any(len(w) > 5 for w in words)          # True
all(w.islower() for w in words)         # True
```

**`zip` сам callback не приймає, але працює в парі з ними:**

```python
pairs = list(zip(words, map(len, words)))       # [('banana', 6), ('fig', 3), ('apple', 5), ('date', 4)]
sorted(pairs, key=lambda pair: pair[1], reverse=True)
# [('banana', 6), ('apple', 5), ('date', 4), ('fig', 3)]
dict(zip(words, map(len, words)))               # {'banana': 6, 'fig': 3, 'apple': 5, 'date': 4}
[w for w, n in zip(words, map(len, words)) if n % 2 == 0]   # ['banana', 'date']
```

**`reduce` — callback, що згортає все в одне значення:**

```python
from functools import reduce

reduce(lambda acc, w: acc + len(w), words, 0)                       # 18
reduce(lambda best, w: w if len(w) > len(best) else best, words)    # 'banana'
```

**`itertools` — ще функції з callback.** `groupby` групує за `key=` (дані спершу відсортуй тим самим ключем!), `takewhile` / `dropwhile` беруть чи пропускають, поки предикат істинний:

```python
from itertools import groupby, takewhile, dropwhile

for length, group in groupby(sorted(words, key=len), key=len):
    print(length, list(group))          # 3 ['fig'] / 4 ['date'] / 5 ['apple'] / 6 ['banana']

nums = [3, 8, 12, 4, 20]
list(takewhile(lambda n: n < 10, nums))     # [3, 8]
list(dropwhile(lambda n: n < 10, nums))     # [12, 4, 20]
```

**Готові callback-и замість `lambda`:** `operator.itemgetter` і `partial` (детально — нижче):

```python
from operator import itemgetter
from functools import partial

sorted(pairs, key=itemgetter(1))        # те саме, що key=lambda pair: pair[1]


def longer_than(limit, word):
    return len(word) > limit

list(filter(partial(longer_than, 4), words))    # ['banana', 'apple']
```

| Функція | Роль callback | Скільки аргументів отримує callback | Що повертає функція |
|---|---|---|---|
| `sorted` / `min` / `max` | `key=` — за чим порівнювати | 1 | список / один елемент |
| `map(f, a, b…)` | перетворити кожен елемент | стільки, скільки послідовностей | ледачий ітератор |
| `filter(f, a)` | предикат: лишити чи ні | 1 | ледачий ітератор |
| `any` / `all` | предикат (через генератор) | — | `True` / `False` |
| `reduce(f, a, поч)` | згорнути: накопичене + наступний | 2 | одне значення |
| `groupby(a, key=f)` | за чим групувати | 1 | пари (ключ, група) |
| `takewhile` / `dropwhile` | предикат: доки брати / пропускати | 1 | ледачий ітератор |

Callback — лише перший крок. Ті самі «функції як значення» тримають і решту патернів уроку: фабрика **створює** callback з налаштуванням, `partial` **налаштовує** готову функцію під callback одного аргументу, декоратор **обгортає** функцію, конвеєр **з'єднує** callback-и в потік, а найкращі callback-и — **чисті** функції: їх безпечно викликати будь-коли й скільки завгодно.

## Функція, що створює функції

Промокоди. Наївно — функція на кожен:

```python
def apply_summer10(bill):
    return bill * 0.9


def apply_student15(bill):
    return bill * 0.85
```

Функції-близнюки відрізняються одним числом. Можна додати параметр — `apply_discount(bill, percent)`, — але тоді кожне місце виклику має знати відсоток, а реєстр «код → знижка» знову стає ланцюжком `if`. Краще **функція, яка створює** функцію-знижку з потрібним відсотком:

```python
def make_discount(percent):
    """Фабрика: повертає функцію, що знижує чек на percent відсотків."""
    def apply(bill):
        return round(bill * (100 - percent) / 100, 2)
    return apply


summer10 = make_discount(10)
student15 = make_discount(15)
print(summer10(540.0), student15(540.0))
print(summer10.__name__)
```

```text
486.0 459.0
apply
```

`make_discount` — **фабрика функцій**: кожен виклик створює нову функцію `apply`. І кожна `apply` **пам'ятає** свій `percent`, хоча `make_discount` давно завершилась. Функцію разом із запам'ятованими змінними зовнішньої функції називають **замиканням** (closure).

Тепер реєстр промокодів — словник, як таблиця команд:

```python
PROMO = {
    "SUMMER10": make_discount(10),
    "STUDENT15": make_discount(15),
    "NIGHT5": make_discount(5),
}

print(PROMO["NIGHT5"](980.0))
```

```text
931.0
```

### Де функція шукає змінні: LEGB

Коли `apply` бачить `percent`, Python шукає ім'я в чотирьох місцях по черзі — правило **LEGB**:

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    L["L — Local<br>змінні самої apply: bill"] --> E["E — Enclosing<br>змінні make_discount: percent"]
    E --> G["G — Global<br>імена модуля: PROMO"]
    G --> B["B — Built-in<br>round, len, print"]
    B --> X["не знайшли<br>NameError"]

    class L,E,G,B step
    class X error
```

`percent` знайшовся на рівні **E** — у функції, що оточує `apply`. Саме тому `apply` бачить його й після того, як `make_discount` повернула результат.

### nonlocal: змінити захоплену змінну

Читати змінну з оточення можна вільно. А **змінити**? Лічильник номерів замовлень:

```python
def make_counter_broken():
    count = 0

    def next_id():
        count += 1
        return count

    return next_id


try:
    make_counter_broken()()
except UnboundLocalError as error:
    print(type(error).__name__)
```

```text
UnboundLocalError
```

Присвоєння `count += 1` робить `count` **локальною** змінною `next_id`, і Python не шукає її в оточенні. А локальна `count` ще не має значення. `nonlocal` каже: це змінна з оточуючої функції, змінюй її там:

```python
def make_counter(start=0):
    count = start

    def next_id():
        nonlocal count
        count += 1
        return count

    return next_id


new_order_id = make_counter()
print(new_order_id(), new_order_id(), new_order_id())

other = make_counter(100)
print(other(), new_order_id())
```

```text
1 2 3
101 4
```

Кожен виклик `make_counter` створює **свій** лічильник: `other` і `new_order_id` не заважають один одному. Функція, що носить із собою власний стан, — це вже майже об'єкт. Саме туди приведе урок 20 про класи.

!!! warning "Пастка: функції в циклі"
    ```python
    fees = [lambda bill: bill + fee for fee in (60, 80, 100)]
    print([f(500) for f in fees])
    ```

    ```text
    [600, 600, 600]
    ```

    Усі три функції бачать **ту саму** змінну `fee` — і вона вже дорівнює 100, коли функції викликають. Замикання пам'ятає змінну, а не її значення в момент створення. Рішення — фабрика: `[make_fee(fee) for fee in (60, 80, 100)]`, де кожен виклик `make_fee` має свій `fee`.

### partial: фабрика, яку не треба писати

Часто загальна функція вже є, а потрібна її «налаштована» версія з частиною зафіксованих аргументів. Це **часткове застосування** (partial application). `functools.partial(функція, аргументи…)` повертає нову функцію, у якій ці аргументи вже підставлені. Образ: кавомашина питає «який напій?» і «яка порція?»; `partial` — кнопка «еспресо»: напій вибрано наперед, лишилося сказати лише порцію.

```python
from functools import partial


def discount(percent, bill):
    return round(bill * (100 - percent) / 100, 2)


summer10_p = partial(discount, 10)            # percent = 10 зафіксовано
print(summer10_p(540.0), make_discount(10)(540.0))

expensive_first = partial(sorted, key=lambda d: d.fare, reverse=True)
print([d.order_id for d in expensive_first(deliveries)])
```

```text
486.0 486.0
[3, 1, 2, 4]
```

**`partial` нічого не обчислює під час створення.** Він лише запам'ятовує функцію і зафіксовані аргументи (`.func`, `.args`, `.keywords`). Розрахунок — пізніше, коли новий об'єкт викличуть:

```python
def loud_discount(percent, bill):
    print(f"  рахую: {bill} мінус {percent} %")
    return round(bill * (100 - percent) / 100, 2)


promo10 = partial(loud_discount, 10)      # тут нічого не друкується
print("partial створено:", type(promo10).__name__, callable(promo10))
print(promo10(540.0))
```

```text
partial створено: partial True
  рахую: 540.0 мінус 10 %
486.0
```

**`partial` — не магія.** Те саме можна написати через `def` або `lambda`; `partial` просто коротший і не вигадує нового імені:

```python
def summer10_def(bill):
    return discount(10, bill)


summer10_lambda = lambda bill: discount(10, bill)
print(summer10_p(540.0), summer10_def(540.0), summer10_lambda(540.0))
```

```text
486.0 486.0 486.0
```

**А ось де `partial` і `lambda` відрізняються.** Відсоток змінили вже після створення обох функцій:

```python
promo_percent = 10
by_lambda = lambda bill: discount(promo_percent, bill)    # читає promo_percent під час ВИКЛИКУ
by_partial = partial(discount, promo_percent)             # запам'ятав 10 під час СТВОРЕННЯ
promo_percent = 50
print(by_lambda(540.0), by_partial(540.0))
```

```text
270.0 486.0
```

`lambda` шукає `promo_percent` у момент виклику — там уже `50`. `partial` отримав **значення** `10` у момент створення. Тому `partial` безпечний у циклах і там, де змінна потім змінюється.

Позиційні аргументи `partial` підставляє **зліва**: `partial(discount, 10)(540.0)` — це `discount(10, 540.0)`. Звідси пастка:

```python
print(partial(discount, 540.0)(10))
print(partial(discount, bill=540.0)(10))
```

```text
-44.0
486.0
```

У першому рядку `540.0` став `percent`, і знижка вийшла 540 %. Щоб зафіксувати не перший параметр, передай його за іменем.

**Каррінг** (currying) — запис функції кількох аргументів як ланцюжка функцій **одного** аргументу: `make_discount(10)(540.0)`. Наша фабрика — це вже каррінг вручну; Python не робить його автоматично, на практиці вистачає `partial`.

!!! tip "partial чи фабрика"
    Загальна функція вже є, треба лише зафіксувати аргументи — `partial`. Потрібна логіка під час створення (перевірка району, як у `make_fee` з практики) чи стан (`nonlocal`) — фабрика.

## Конвеєр з функцій { #pipeline }

Ціна замовлення проходить кілька кроків: знижка за промокодом, вартість доставки за районом, округлення до гривні. Кожен крок — функція «число → число». А раз функції — дані, **список кроків** — теж дані:

```python
def add_fee(bill):
    return bill + 80


def to_uah(bill):
    return round(bill)


def run_pipeline(value, steps):
    for step in steps:
        value = step(value)
    return value


checkout = [PROMO["SUMMER10"], add_fee, to_uah]
print(run_pipeline(540.0, checkout))
print(run_pipeline(540.0, [add_fee, PROMO["SUMMER10"], to_uah]))
```

```text
566
558
```

Той самий чек, ті самі кроки — різний результат. У другому варіанті знижку отримала й доставка. **Порядок кроків — це бізнес-правило**, і тепер воно записане в одному місці: у списку `checkout`, а не розмазане по коду.

`run_pipeline` — це згортка: накопичене значення — ціна, елементи — кроки, операція — «застосуй крок». Той самий результат одним рядком: `reduce(lambda value, step: step(value), checkout, 540.0)` → `566`.

```mermaid
flowchart TD
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef decision fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef error    fill:#ffebee,stroke:#c62828,stroke-width:3px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    A["540.0<br>чек кафе"] --> B["SUMMER10<br>486.0"]
    B --> C["add_fee<br>566.0"]
    C --> D["to_uah<br>566"]

    class A,B,C step
    class D success
```

### Композиція: склеїти кроки в одну функцію

`run_pipeline` одразу **виконує** кроки. А іноді потрібна сама **функція** «знижка → доставка → округлення», щоб передати її далі — у `map`, у callback, у словник. Це **композиція**: з кількох функцій зробити одну:

```python
def pipe(*steps):
    """Склеїти кроки в одну функцію: pipe(f, g, h)(x) == h(g(f(x)))."""
    return lambda value: reduce(lambda acc, step: step(acc), steps, value)


price = pipe(PROMO["SUMMER10"], add_fee, to_uah)
print(type(price).__name__)
print(price(540.0), run_pipeline(540.0, [PROMO["SUMMER10"], add_fee, to_uah]))
print(list(map(price, [540.0, 320.0])))
```

```text
function
566 566
[566, 368]
```

`pipe` — функція вищого порядку: приймає функції, повертає функцію і нічого не рахує, доки `price` не викличуть. У математиці композицію записують справа наліво: `(f ∘ g)(x) = f(g(x))`; `pipe` читається зліва направо, як конвеєр.

### partial у конвеєрі: дані, конфігурація і впровадження залежностей { #pipeline-partial }

Досі кроки отримували лише ціну. Тепер **замовлення** — словник із сумою, районом і промокодом. А в кроків різні потреби: знижці потрібен **довідник промокодів**, доставці — **тариф**. Проте `run_pipeline` викликає кожен крок **з одним аргументом**: `value = step(value)`.

```python
PROMOS = {"SUMMER10": 10, "VIP20": 20, "WELCOME5": 5}                    # конфігурація: правила знижок

order = {"total": 540, "district": "Оболонь", "promo": "SUMMER10"}       # дані: приходять під час роботи


def validate_order(order):
    if order["total"] <= 0:
        raise ValueError("порожнє замовлення")
    return order


def apply_promo(order, promos):
    code = order.get("promo")
    if not code:
        return order
    if code not in promos:
        raise ValueError(f"невідомий промокод: {code}")
    return {**order, "total": order["total"] * (100 - promos[code]) / 100}


def add_delivery(order, fee):
    return {**order, "total": order["total"] + fee}


def round_total(order, digits=2):
    return {**order, "total": round(order["total"], digits)}
```

Якщо покласти `apply_promo` у конвеєр як є, конвеєр передасть лише `order`, а `promos` узяти нізвідки:

```python
run_pipeline(order, [validate_order, apply_promo, round_total])
```

```text
TypeError: apply_promo() missing 1 required positional argument: 'promos'
```

`partial` **заздалегідь** підставляє другий аргумент — і всі кроки стають однаковими зовні: «отримай замовлення — поверни замовлення»:

```python
CHECKOUT = [
    validate_order,
    partial(apply_promo, promos=PROMOS),   # довідник знижок зафіксовано
    partial(add_delivery, fee=80),         # тариф зафіксовано
    round_total,                           # digits=2 — значення за замовчуванням
]

print(run_pipeline(order, CHECKOUT))
```

```text
{'total': 566.0, 'district': 'Оболонь', 'promo': 'SUMMER10'}
```

Ми фіксуємо **не знижку 10 %**, а **довідник** знижок. Конкретний промокод кожне замовлення приносить саме:

```python
orders_today = [
    {"total": 540, "district": "Оболонь", "promo": "SUMMER10"},
    {"total": 320, "district": "Поділ", "promo": None},
    {"total": 980, "district": "Печерськ", "promo": "VIP20"},
]
for o in orders_today:
    print(o["promo"], "->", run_pipeline(o, CHECKOUT)["total"])
```

```text
SUMMER10 -> 566.0
None -> 400
VIP20 -> 864.0
```

**Інша конфігурація — той самий код.** Узимку діють інші промокоди. Функції не змінюються, змінюється лише те, що ми «вставили» через `partial`. У реальній системі `PROMOS` прийде з бази даних чи файлу налаштувань — конвеєр переписувати не доведеться:

```python
WINTER_PROMOS = {"SNOW15": 15}
WINTER_CHECKOUT = [validate_order, partial(apply_promo, promos=WINTER_PROMOS),
                   partial(add_delivery, fee=80), round_total]

print(run_pipeline({"total": 540, "district": "Оболонь", "promo": "SNOW15"}, WINTER_CHECKOUT)["total"])
```

```text
539.0
```

| Поняття | У нашому прикладі |
|---|---|
| Дані | `order` — сума, район, промокод; щоразу нові |
| Конфігурація | `PROMOS`, тариф `80` — правила, що змінюються рідко |
| `partial` | прив'язує конфігурацію до функції наперед |
| Конвеєр | передає замовлення по черзі через кроки з одним інтерфейсом `step(order)` |

!!! tip "Впровадження залежностей"
    `partial` не замінює бізнес-логіку: логіка (`apply_promo`) обробляє дані, що приходять під час роботи, а `partial` лише **налаштовує** функцію наперед. Коли функція отримує те, від чого залежить (довідник, тариф), ззовні, а не бере сама з глобальної змінної, — це **впровадження залежностей** (dependency injection). Таку функцію легко перевірити з тестовим довідником і легко переналаштувати.

**Спробуй сам.** `DISTRICT_FEES = {"Поділ": 60, "Оболонь": 80, "інше": 100}`. Напиши `add_district_fee(order, fees)` — доставка за `order["district"]`, для невідомого району `fees["інше"]` — і збери `CHECKOUT_BY_DISTRICT`: перевірка → промокод → доставка за районом → округлення. Для `orders_today` має вийти `[566.0, 380, 884.0]`.

??? success "Розв'язок"
    ```python
    def add_district_fee(order, fees):
        fee = fees.get(order["district"], fees["інше"])
        return {**order, "total": order["total"] + fee}


    CHECKOUT_BY_DISTRICT = [
        validate_order,
        partial(apply_promo, promos=PROMOS),
        partial(add_district_fee, fees=DISTRICT_FEES),
        round_total,
    ]
    print([run_pipeline(o, CHECKOUT_BY_DISTRICT)["total"] for o in orders_today])   # [566.0, 380, 884.0]
    ```

### Лінивий конвеєр: дані йдуть по одному

`run_pipeline` проводить через кроки **одне** значення. А якщо даних мільйон — доставки з файлу чи БД? Збирати їх у список, потім ще один список після фільтра, потім ще один після `map` — дорого. `map`, `filter` і генератори ліниві, тож з них складається **конвеєр для потоку**. Обгорнемо кроки так, щоб вони друкували свої виклики:

```python
def trace(name, fn):
    def wrapped(x):
        print(f"  {name}({x})")
        return fn(x)
    return wrapped


stream = iter(fares)                     # як рядки файлу: приходять по одному
expensive = filter(trace("filter", lambda fare: fare >= 200), stream)
with_fee = map(trace("map", lambda fare: fare + 20), expensive)
print("конвеєр зібрано — ще нічого не пораховано")

for total in with_fee:
    print("отримав", total)
```

```text
конвеєр зібрано — ще нічого не пораховано
  filter(230)
  map(230)
отримав 250
  filter(180)
  filter(270)
  map(270)
отримав 290
  filter(150)
```

Кроки **чергуються**: кожен елемент проходить увесь конвеєр, і лише тоді береться наступний. Проміжних списків немає. На великих даних різниця відчутна:

```python
import sys
from itertools import islice

big = range(1_000_000)
print("список:", sys.getsizeof([x * 2 for x in big]), "байт")
print("map:   ", sys.getsizeof(map(lambda x: x * 2, big)), "байт")


def delivery_stream(n):
    """Генератор: мільйон доставок, але в пам'яті — завжди одна."""
    for i in range(n):
        yield Delivery(i, "Поділ", 100 + i % 300, "D-1")


top3 = islice(filter(lambda d: d.fare >= 390, delivery_stream(1_000_000)), 3)
print([d.order_id for d in top3])
```

```text
список: 8448728 байт
map:    48 байт
[290, 291, 292]
```

Список займає мегабайти, `map` — кілька десятків байтів: він зберігає не результати, а «рецепт». `islice(дані, 3)` бере перші три елементи й зупиняє весь конвеєр — з мільйона доставок генератор створив лише 293. Збирай конвеєр з генераторів, `map`, `filter`, `islice` і перетворюй у список лише в самому кінці — або взагалі ні: `sum`, `for`, запис у файл.

### Кроки мають бути чистими

Конвеєр працює, лише якщо кожен крок **чистий** (урок 8): отримує значення, повертає нове й нічого не змінює навколо. Крок, який змінює вхідний список, ламає все, що йде після нього — і все, що використовує той самий список:

```python
def add_packaging_bad(items):
    items.append("пакет")
    return items


def add_packaging(items):
    return items + ["пакет"]


cart = ["борщ", "вареники"]
print(add_packaging(cart), cart)
print(add_packaging_bad(cart), cart)
```

```text
['борщ', 'вареники', 'пакет'] ['борщ', 'вареники']
['борщ', 'вареники', 'пакет'] ['борщ', 'вареники', 'пакет']
```

Чиста версія повернула новий список і не зачепила `cart`. Нечиста змінила кошик клієнта: після другого виклику «пакет» опиниться там двічі.

**Чиста функція** (pure function) — це дві умови разом:

1. **Той самий вхід → той самий результат.** Результат залежить лише від аргументів, а не від часу, глобальних змінних чи файлів.
2. **Немає побічних ефектів** (side effects): не змінює аргументи й глобальні змінні, не друкує, не пише у файл чи БД, не надсилає SMS.

Які з цих функцій чисті?

```python
from datetime import datetime

shift_total = 0


def add_to_shift(fare):                      # змінює глобальну змінну
    global shift_total
    shift_total += fare
    return shift_total


def fee_logged(district):                    # друкує — це теж ефект
    print("  рахую доставку:", district)
    return fee_for(district)


def night_fee(district):                     # прихований вхід — годинник
    return fee_for(district) * (2 if datetime.now().hour >= 22 else 1)


def surge_fee(district, hour):               # усе, від чого залежить, — в аргументах
    return fee_for(district) * (2 if hour >= 22 else 1)


print(add_to_shift(230), add_to_shift(230))
print(surge_fee("Поділ", 23), surge_fee("Поділ", 23), surge_fee("Поділ", 12))
```

```text
230 460
120 120 60
```

Чиста лише `surge_fee`. `add_to_shift` з тим самим аргументом повертає різне. `fee_logged` рахує правильно, але сто викликів — сто рядків у консолі. `night_fee` залежить від того, **коли** її викликали: тест, що пройшов удень, упаде вночі. `surge_fee` — той самий код, але годину передають аргументом. Прийом універсальний: **прихований вхід зроби аргументом**.

**Незмінність** (immutability) — найпростіший спосіб не зламати дані: взяти тип, який змінити не можна. `Delivery` — `NamedTuple`, тобто кортеж. Щоб «змінити» вартість, створюємо нову доставку, а стара лишається як була:

```python
d = deliveries[0]
discounted = d._replace(fare=d.fare - 30)
print(d.fare, discounted.fare)
d.fare = 0
```

```text
230 200
AttributeError: can't set attribute
```

Навіщо все це: **передбачуваність** (результат видно з аргументів), **тести** (`assert f(x) == y` без підготовки стану), **порядок і повтор** (чисті кроки можна переставляти, кешувати), **паралельність** (немає спільного стану — нема кому заважати).

### Декоратор — це теж фабрика

Декоратор з уроку 10 тепер розкладається на знайомі частини: функція, яка **приймає** функцію (вищого порядку), **створює** нову (фабрика) і **пам'ятає** оригінал (замикання):

```python
from functools import wraps


def log_calls(func):
    @wraps(func)
    def wrapper(*args):
        result = func(*args)
        print(f"{func.__name__}{args} -> {result}")
        return result
    return wrapper


@log_calls
def add_fee_logged(bill):
    return bill + 80


add_fee_logged(486.0)
```

```text
add_fee_logged(486.0,) -> 566.0
```

Декоратор можна застосувати й без `@` — як звичайну фабрику, наприклад до всіх кроків конвеєра: `logged = [log_calls(step) for step in checkout]`. Самі кроки лишаються чистими, лог додано **ззовні**.

### Мемоїзація: декоратор, що пам'ятає результати

Чиста функція для тих самих аргументів **завжди** повертає те саме — отже, результат можна запам'ятати й удруге не рахувати. Це **мемоїзація** (memoization); готовий декоратор — `functools.lru_cache`. Нехай час доїзду рахує повільний сервіс карт, а `print` показує, коли функція **справді** працює:

```python
from functools import lru_cache


@lru_cache(maxsize=128)
def route_minutes(district):
    """Нібито повільний запит до сервісу карт."""
    print(f"  рахую маршрут до {district}...")
    return {"Поділ": 15, "Оболонь": 25, "Печерськ": 20}.get(district, 40)


for d in deliveries:
    print(f"№{d.order_id} {d.district}: {route_minutes(d.district)} хв")
print(route_minutes.cache_info())
```

```text
  рахую маршрут до Оболонь...
№1 Оболонь: 25 хв
  рахую маршрут до Поділ...
№2 Поділ: 15 хв
№3 Оболонь: 25 хв
  рахую маршрут до Печерськ...
№4 Печерськ: 20 хв
CacheInfo(hits=1, misses=3, maxsize=128, currsize=3)
```

Для доставки №3 Оболонь уже в кеші: функція не викликалась (`hits=1`). `maxsize=128` — скільки результатів пам'ятати; найдавніше використані витісняються (least recently used). Без обмеження — `@functools.cache`.

!!! warning "Кешувати можна лише чисті функції"
    При влучанні в кеш тіло функції **не виконується** — навіть `print` вище. `night_fee` з `@lru_cache` назавжди запам'ятає денний тариф, а функція, що надсилає SMS, надішле його лише раз. І аргументи мають бути **хешованими**, як ключі словника: `route_minutes(["Поділ"])` → `TypeError: unhashable type: 'list'`.

## Чисте ядро, ефекти на краях

Головний принцип функціональної архітектури — **відокремити обчислення від побічних ефектів**:

- **чисте ядро** (pure core) — уся бізнес-логіка: чисті функції, що отримують дані й повертають дані;
- **ефекти на краях** (side effects at the edges) — введення, файли, БД, `print`, SMS: маленькі функції на межі програми, які лише передають дані з ядра у світ.

```mermaid
flowchart LR
    classDef step     fill:#eceff1,stroke:#546e7a,stroke-width:1px,color:#1a1a1a;
    classDef success  fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1a1a1a;
    classDef warning  fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#1a1a1a;

    I["край: вхід<br>input, файл, БД"] --> C["чисте ядро<br>checkout, PROMO, shift_messages<br>перевіряється assert"]
    C --> O["край: вихід<br>print, SMS, Telegram, БД"]

    class I,O warning
    class C success
```

**Задача:** наприкінці зміни кожен водій отримує повідомлення з виторгом. «В лоб» підрахунок і надсилання змішані в одній функції:

```python
from collections import Counter


def close_shift_mixed(deliveries):
    totals = Counter()
    for d in deliveries:
        totals[d.driver] += d.fare
    for driver in sorted(totals):
        print(f"SMS {driver}: за зміну {totals[driver]} грн")
```

Перевірити суми можна, лише перехопивши `print`; для Telegram доведеться скопіювати підрахунок. Розріжемо: **ядро** рахує й повертає тексти, **край** лише надсилає — через callback:

```python
def shift_messages(deliveries):
    """Чисте ядро: доставки -> тексти повідомлень. Нічого не надсилає."""
    totals = Counter()
    for d in deliveries:
        totals[d.driver] += d.fare
    return [f"{driver}: за зміну {totals[driver]} грн" for driver in sorted(totals)]


def close_shift(deliveries, notify):
    """Край: тут і тільки тут побічний ефект."""
    for text in shift_messages(deliveries):
        notify(text)


assert shift_messages(deliveries) == [
    "D-1: за зміну 180 грн", "D-2: за зміну 150 грн", "D-3: за зміну 500 грн",
]
assert shift_messages([]) == []
close_shift(deliveries, notify_sms)
```

```text
SMS: D-1: за зміну 180 грн
SMS: D-2: за зміну 150 грн
SMS: D-3: за зміну 500 грн
```

`shift_messages` змінює `totals`, але це її **власна** локальна змінна, створена в цьому виклику, — ззовні цього не видно, тож функція чиста. Ядро тестується одним `assert`, а канал виводу міняється аргументом. Так побудований і `checkout` з практики нижче: він **повертає** ціну, а не друкує її.

Поглиблення: [Pure Functions & Immutability](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/pattern_05_pure_functions.md) — від проблеми до «pure core» покроково.

## Практика { #practice }

### Розібраний приклад: оформлення замовлення

Зберемо все разом: реєстр промокодів, вартість доставки за районом, конвеєр і команди.

```python linenums="1" hl_lines="2 6 7 8 12 13 22 25 31 32 33"
FEES = {"Поділ": 60, "Оболонь": 80, "Печерськ": 90}


def make_fee(district):
    """Фабрика: крок конвеєра, що додає вартість доставки в район."""
    if district not in FEES:
        raise ValueError(f"не доставляємо в район {district}")
    fee = FEES[district]

    def add(bill):
        return bill + fee
    return add


def checkout_steps(promo_code, district):
    """Кроки для замовлення: знижка (якщо є промокод) → доставка → гривні."""
    steps = []
    if promo_code:
        if promo_code not in PROMO:
            raise ValueError(f"промокод {promo_code} не дійсний")
        steps.append(PROMO[promo_code])
    steps.append(make_fee(district))
    steps.append(to_uah)
    return steps


def checkout(bill, promo_code, district):
    return run_pipeline(bill, checkout_steps(promo_code, district))


CHECKOUT_CASES = [(540.0, "SUMMER10", "Оболонь"), (320.0, None, "Поділ"),
                  (980.0, "STUDENT15", "Печерськ"), (540.0, "FREE100", "Поділ"),
                  (540.0, None, "Троєщина")]

for bill, code, district in CHECKOUT_CASES:
    try:
        print(bill, code, district, "->", checkout(bill, code, district))
    except ValueError as error:
        print(bill, code, district, "-> помилка:", error)
```

```text
540.0 SUMMER10 Оболонь -> 566
320.0 None Поділ -> 380
980.0 STUDENT15 Печерськ -> 923
540.0 FREE100 Поділ -> помилка: промокод FREE100 не дійсний
540.0 None Троєщина -> помилка: не доставляємо в район Троєщина
```

Що відбувається в ключових рядках:

- **рядок 2** — вартість доставки — дані, а не `if` для кожного району;
- **рядки 6–8, 12–13** — фабрика `make_fee` перевіряє район один раз, а функція `add` пам'ятає `fee` через замикання;
- **рядки 22, 25** — список кроків збирається з функцій: промокод береться з реєстру `PROMO`, доставка — з фабрики, округлення — готова `to_uah`;
- **рядки 31–33** — `checkout` не знає, які саме кроки виконує. Новий крок — рядок у `checkout_steps`, а не переписаний `checkout`;
- помилки — `ValueError` з поясненням, як у модулі 1: промокод і район перевіряються **до** обчислень.

### Два канали: on_success і on_error

У циклі вище `try/except` і `print` живуть у коді, що викликає `checkout`, — і кожне нове місце виклику (бот, сайт, звіт) повторить цю обробку. Передамо **дві** функції: для успіху й для помилки. Обчислення лише вирішує, **в який канал** віддати результат. Це callback, тільки на дві колії; підхід називають railway-oriented programming:

```python
def place_order(bill, promo_code, district, on_success, on_error):
    """Рахує замовлення і віддає результат в один із двох каналів."""
    try:
        total = checkout(bill, promo_code, district)
    except ValueError as error:
        on_error(f"{district}, {promo_code}: {error}")
    else:
        on_success(total)


accepted, rejected = [], []
for bill, code, district in CHECKOUT_CASES:
    place_order(bill, code, district, accepted.append, rejected.append)
print("прийнято:", accepted)
print("відхилено:", rejected)

place_order(540.0, None, "Троєщина",
            on_success=lambda total: print("✅ до сплати", total),
            on_error=lambda message: print("❌", message))
```

```text
прийнято: [566, 380, 923]
відхилено: ['Поділ, FREE100: промокод FREE100 не дійсний', 'Троєщина, None: не доставляємо в район Троєщина']
❌ Троєщина, None: не доставляємо в район Троєщина
```

!!! warning "Лови лише очікувані помилки"
    `except ValueError`, а не `except Exception`. `ValueError` — «замовлення некоректне», його місце — канал `on_error`. А `TypeError` чи `NameError` — баг у коді: якби `place_order` ловив усе, баг тихо став би «відхиленим замовленням».

### Зміни приклад: команда drivers

Додай у таблицю `COMMANDS` з розділу про словник команд нову команду `drivers`. Вона отримує список доставок і повертає рядок з водіями за виторгом, від більшого до меншого:

```text
D-3 500, D-1 180, D-2 150
```

**Критерії перевірки:**

- `run` не змінюється — лише нова функція і рядок у `COMMANDS`;
- виторг рахується за один прохід (`Counter` або словник з `get`);
- сортування — `sorted(..., key=…, reverse=True)` з `lambda` або `dict.get` як ключем;
- `run("fly", deliveries)` у підказці показує й нову команду.

??? tip "Підказка"
    `Counter` уміє додавати: `totals[d.driver] += d.fare`. Потім `sorted(totals, key=totals.get, reverse=True)` дає водіїв у потрібному порядку, а `", ".join(f"{name} {totals[name]}" for name in …)` — рядок.

### Спробуй самостійно: промокод з обмеженням

Маркетинг роздає **обмежені** промокоди: `LUCKY20` діє лише для перших трьох замовлень. Напиши фабрику `make_limited_discount(percent, uses)`:

- повертає функцію `apply(bill)` зі знижкою `percent`, як `make_discount`;
- кожен виклик зменшує кількість використань, що лишилися;
- коли використань не лишилося — `apply` піднімає `ValueError("промокод вичерпано")`.

```text
lucky = make_limited_discount(20, 3)
lucky(500.0)  →  400.0
lucky(500.0)  →  400.0
lucky(250.0)  →  200.0
lucky(500.0)  →  ValueError: промокод вичерпано
```

**Правила:**

- лічильник живе в замиканні, `nonlocal` — без глобальних змінних;
- два промокоди, створені окремими викликами фабрики, мають незалежні лічильники;
- `apply` можна покласти в `PROMO` і використати в `checkout` без змін.

### Знайди помилку

Кожен фрагмент — справжня помилка початківця. Що піде не так?

```python
# 1
sum = sum([540.0, 320.0])
total_fares = sum([230, 180])

# 2
code = "summer10"
if code.isupper:
    print("код у верхньому регістрі")

# 3
districts = ["Оболонь", "Поділ", "Печерськ"]
print(sorted(districts, key=len(districts)))
```

??? success "Відповіді"

    1. Перший рядок **перезаписав** вбудовану функцію `sum` числом `860.0`. Другий рядок пробує викликати число: `TypeError: 'float' object is not callable`. Не називай змінні іменами вбудованих функцій: `total_bills = sum(...)`.
    2. `code.isupper` без дужок — сама функція, а функція завжди істинна. Умова виконається для будь-якого рядка. Потрібен виклик: `code.isupper()`.
    3. `len(districts)` — це `3`, число, а не функція. `sorted` спробує викликати `3(...)` і впаде з `TypeError`. Треба передати саму функцію: `key=len`.

## Підсумок

| Поняття | Що запам'ятати |
|---|---|
| Функція — об'єкт | `f` — функція, `f()` — її результат; можна в змінну, список, словник |
| Словник команд | `COMMANDS[name](...)` замість ланцюжка `if`; нова команда — рядок |
| Функція вищого порядку | приймає чи повертає функцію: `sorted(key=…)`, `map`, декоратори |
| `key=` | функція одного аргументу; повертаються самі елементи, не ключі |
| `lambda` | функція з одного виразу, щоб одразу передати; з іменем — пиши `def` |
| `map`, `filter` | перетворити кожен / лишити частину; ліниві, одноразові; часто — comprehension |
| `zip` | зшиває за номером, зупиняється на найкоротшій; `strict=True`, `zip_longest`; `enumerate` — `zip` з лічильником |
| `any`, `all` | хоч один / кожен; зупиняються рано; `all([])` — `True` |
| Callback | функція-аргумент, яку викликають у потрібний момент |
| Фабрика й замикання | функція створює функцію, а та пам'ятає змінні оточення |
| LEGB, `nonlocal` | порядок пошуку імен; `nonlocal`, щоб змінити змінну оточення |
| `reduce` | своя згортка: `f(накопичене, елемент)`; початкове — для порожніх даних |
| Конвеєр | список функцій-кроків; порядок — правило; кроки — чисті |
| Чиста функція | той самий вхід → той самий результат; без побічних ефектів |
| Чисте ядро | обчислення — чисті функції; `print`, SMS, БД — на краях |
| `partial` | фіксує аргументи зліва (інші — за іменем); значення береться під час створення; готова фабрика |
| Композиція | `pipe(f, g, h)` — одна функція з кількох кроків |
| Впровадження залежностей | `partial(apply_promo, promos=PROMOS)`: конфігурація — наперед, дані — під час виклику |
| Декларативний стиль | кажеш *що* зробити з даними, а не *як*; функціональний стиль — де він читається краще |
| Лінивий конвеєр | `map` / `filter` / генератори — по одному елементу, без проміжних списків; `islice` |
| `@lru_cache` | пам'ятає результати; лише чисті функції з хешованими аргументами |
| `on_success` / `on_error` | два канали замість `try/except` у кожному місці виклику |

### Самоперевірка

1. Чим `fee_for` відрізняється від `fee_for("Поділ")`?
2. Чому `list(m)` для того самого `map` удруге дає `[]`?
3. Скільки пар дасть `zip([1, 2, 3], ["a", "b"])` і як не пропустити різницю довжин?
4. Чому `any(f(x) for x in xs)` може викликати `f` один раз, а `any([f(x) for x in xs])` — завжди для кожного?
5. Що дає словник команд порівняно з ланцюжком `if`?
6. Навіщо `dispatch` приймає `notify` аргументом, а не викликає SMS сама?
7. Чому `summer10` пам'ятає `percent = 10`, хоча `make_discount` вже завершилась?
8. Чому без `nonlocal` лічильник падає з `UnboundLocalError`?
9. Чому всі функції з `[lambda bill: bill + fee for fee in (60, 80, 100)]` додають 100?
10. Чому порядок кроків у конвеєрі змінює ціну? Що буде, якщо крок змінює вхідний список?
11. Назви дві умови чистої функції. Чим `night_fee` нечиста і як її виправити?
12. Що таке «чисте ядро, ефекти на краях»? Як розрізати функцію, що і рахує, і друкує?
13. Що поверне `partial(discount, 540.0)(10)` і чому? Як зафіксувати `bill`?
14. Чому лінивий конвеєр не створює проміжних списків? Що робить `islice`?
15. Чому `@lru_cache` не можна ставити на `night_fee` чи на функцію, що надсилає SMS?
16. Навіщо `place_order` два callback-и і чому він ловить лише `ValueError`?
17. Чим декларативний код відрізняється від імперативного? Назви три ідеї функціональної парадигми.
18. Чому `dict(zip(districts, fares))` дає три ключі, а не чотири? Коли брати `zip_longest`?
19. `extra` змінили після створення `lambda bill: bill + extra`. Яке значення візьме `lambda`? Як зафіксувати поточне?
20. Чим `partial(discount, promo_percent)` відрізняється від `lambda bill: discount(promo_percent, bill)`?
21. Навіщо в `CHECKOUT` писати `partial(apply_promo, promos=PROMOS)`, а не просто `apply_promo`? Що тут дані, а що конфігурація?
22. Що повертає `pipe(f, g, h)` і чим це відрізняється від `run_pipeline`?

??? success "Відповіді"

    1. `fee_for` — сама функція, об'єкт. `fee_for("Поділ")` — результат виклику, число `60`.
    2. `map` — ледачий ітератор: перший `list` його вичерпав. Збережи результат у список.
    3. Дві: `zip` зупиняється на найкоротшій. `zip(..., strict=True)` підніме `ValueError`.
    4. Генераторний вираз дає значення по одному, і `any` зупиняється на першому істинному. Квадратні дужки спершу будують увесь список.
    5. Нова команда — функція й один рядок у словнику, `run` не змінюється; перелік команд для підказки береться з того самого словника.
    6. Щоб спосіб повідомлення обирав той, хто викликає: SMS, Telegram, журнал чи список у тесті. `dispatch` від цього не змінюється.
    7. `apply` — замикання: разом із функцією зберігаються змінні оточуючої функції, які вона використовує.
    8. Присвоєння `count += 1` робить `count` локальною змінною `next_id`, а локальна ще не має значення. `nonlocal` каже шукати й змінювати її в оточуючій функції.
    9. Замикання пам'ятає **змінну** `fee`, а не її значення в момент створення. Коли функції викликають, цикл уже завершився, і `fee` дорівнює 100.
    10. Кожен крок працює з результатом попереднього: знижка до доставки і після — різні суми. Крок, що змінює вхідний список, змінює дані для всіх наступних кроків і для всього коду, який тримає той самий список.
    11. Той самий вхід → той самий результат, і жодних побічних ефектів. `night_fee` читає годинник — прихований вхід; годину треба передати аргументом, як у `surge_fee`.
    12. Обчислення — чисті функції, що повертають дані; `print`, SMS, БД — у маленьких функціях на краю. Підрахунок — у функцію, що повертає тексти; надсилання — у функцію, що отримує `notify`.
    13. `-44.0`: `540.0` підставився першим, як `percent`. Треба `partial(discount, bill=540.0)`.
    14. Кожен елемент проходить усі кроки, лише тоді береться наступний. `islice` бере перші n і зупиняє весь конвеєр.
    15. Кеш не викликає функцію вдруге: прихований вхід (годинник) більше не читається, а побічний ефект (SMS) не повторюється.
    16. Обчислення не знає, що робити з результатом — це вирішує той, хто викликає. `ValueError` — некоректне замовлення, інші помилки — баги, їх не можна ховати.
    17. Імперативний описує *як* (лічильники, зміна змінних), декларативний — *що* зробити з даними. Ідеї: функції першого класу, функції вищого порядку, чисті функції, незмінність, композиція, лінивість.
    18. Ключ `Оболонь` повторюється, друга пара перезаписує першу. `zip_longest` — коли різна довжина нормальна і нічого не можна загубити.
    19. Нове: тіло `lambda` читає змінну під час виклику. Зафіксувати — `lambda bill, extra=extra: bill + extra` або `partial`.
    20. `partial` запам'ятовує **значення** під час створення; `lambda` читає змінну під час виклику.
    21. Конвеєр викликає кроки з одним аргументом; `partial` наперед підставляє довідник. Дані — `order`, конфігурація — `PROMOS` і тариф.
    22. Нову функцію, яка нічого не рахує, доки її не викличуть; `run_pipeline` виконує кроки одразу й повертає результат.

### Що далі

- Ноутбук заняття: [Відкрити вправи в Colab](https://colab.research.google.com/github/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/note_lesson_19_functions_first_class_student.ipynb){ .md-button .md-button--primary } [Переглянути розв’язки](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/note_lesson_19_functions_first_class.ipynb){ .solutions-link } — сервіс доставки: прогнози, вправи з перевірками, три баги і міні-проєкт — конвеєр для промокодів.
- Поглиблення — п'ять патернів покроково, «від проблеми до рішення»: [Callback](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/pattern_01_callback.md), [Function Factory](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/pattern_02_factory.md), [Decorator](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/pattern_03_decorator.md), [Pipeline](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/pattern_04_pipeline.md), [Pure Functions](https://github.com/NikoriakViktor/PY-Course-Victor-Nikoriak-11-11-2026/blob/main/module_2/lessons/lesson_19_functions_first_class/pattern_05_pure_functions.md).
- Наступне заняття — урок 20 «Класи, простір імен». Лічильник `make_counter` — це дані й функція разом. Клас зробить це явно: дані — атрибути, функції — методи.

## Документація і джерела

- [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html) — функції вищого порядку, `map`, `filter`, `lambda`
- [Sorting Techniques: Key Functions](https://docs.python.org/3/howto/sorting.html#key-functions)
- Довідник: [lambda-вирази](https://docs.python.org/3/reference/expressions.html#lambda), [перевірка істинності](https://docs.python.org/3/library/stdtypes.html#truth-value-testing), [ітератор](https://docs.python.org/3/glossary.html#term-iterator); туторіал: [розпакування аргументів `*`](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists)
- Туторіал: [Lambda Expressions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions); довідник: [`nonlocal`](https://docs.python.org/3/reference/simple_stmts.html#the-nonlocal-statement), [правила пошуку імен](https://docs.python.org/3/reference/executionmodel.html#resolution-of-names)
- Вбудовані функції: [`sorted`](https://docs.python.org/3/library/functions.html#sorted), [`max`](https://docs.python.org/3/library/functions.html#max), [`map`](https://docs.python.org/3/library/functions.html#map), [`filter`](https://docs.python.org/3/library/functions.html#filter), [`zip`](https://docs.python.org/3/library/functions.html#zip), [`any`](https://docs.python.org/3/library/functions.html#any), [`all`](https://docs.python.org/3/library/functions.html#all); [`functools.reduce`](https://docs.python.org/3/library/functools.html#functools.reduce), [`functools.partial`](https://docs.python.org/3/library/functools.html#functools.partial), [`functools.lru_cache`](https://docs.python.org/3/library/functools.html#functools.lru_cache), [`functools.cache`](https://docs.python.org/3/library/functools.html#functools.cache), [`itertools.islice`](https://docs.python.org/3/library/itertools.html#itertools.islice), [`itertools.zip_longest`](https://docs.python.org/3/library/itertools.html#itertools.zip_longest), [`itertools.groupby`](https://docs.python.org/3/library/itertools.html#itertools.groupby), [`enumerate`](https://docs.python.org/3/library/functions.html#enumerate), [`operator.itemgetter`](https://docs.python.org/3/library/operator.html#operator.itemgetter), [`functools.wraps`](https://docs.python.org/3/library/functools.html#functools.wraps)
- [Functional Programming HOWTO: модуль functools](https://docs.python.org/3/howto/functional.html#the-functools-module); [`typing.NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple) і [`_replace`](https://docs.python.org/3/library/collections.html#collections.somenamedtuple._replace)
- Для охочих: MIT 6.0001, [лекція 4 «Decomposition, Abstraction, Functions»](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/resources/lecture-4-decomposition-abstraction-and-functions/) — функції, специфікації, область видимості, функції як аргументи.
