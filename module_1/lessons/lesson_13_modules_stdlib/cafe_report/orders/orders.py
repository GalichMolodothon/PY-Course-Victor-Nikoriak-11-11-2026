"""Чеки кафе: сирі записи з каси і перетворення на Order з уроку 8."""
import random
from datetime import datetime, timedelta
from typing import NamedTuple

from rules.rules import day_from_timestamp, meal_type_from_hour


class RawOrder(NamedTuple):
    """Чек, як його віддає каса: з міткою часу."""
    total_bill: float
    tip: float
    size: int
    timestamp: datetime


class Order(NamedTuple):
    """Чек, як його рахує звіт з уроку 8."""
    total_bill: float
    tip: float
    day: str
    time: str
    size: int


def generate_raw_orders(n, seed=None):
    """n випадкових чеків за 2023–2024 роки, кафе працює з 9:00 до 23:00."""
    rng = random.Random(seed)
    start = datetime(2023, 1, 1)
    days = (datetime(2025, 1, 1) - start).days
    raw_orders = []
    for _ in range(n):
        timestamp = start + timedelta(days=rng.randrange(days),
                                      hours=rng.randint(9, 22),
                                      minutes=rng.randint(0, 59))
        bill = round(rng.uniform(150, 1500), 2)
        tip = round(bill * rng.uniform(0, 0.15), 2)
        raw_orders.append(RawOrder(bill, tip, rng.randint(1, 6), timestamp))
    return raw_orders


def in_month(raw, year, month):
    """Чи належить чек до вказаного місяця."""
    return raw.timestamp.year == year and raw.timestamp.month == month


# Набір seaborn "tips" (урок 8): дні й прийоми їжі англійською → як у rules.DAYS
TIPS_DAYS = {"Thur": "чт", "Fri": "пт", "Sat": "сб", "Sun": "нд"}
TIPS_TIMES = {"Lunch": "обід", "Dinner": "вечеря"}


def orders_from_tips(rows):
    """Рядки набору tips (словники) -> list[Order]."""
    return [
        Order(
            total_bill=float(row["total_bill"]),
            tip=float(row["tip"]),
            day=TIPS_DAYS[str(row["day"])],
            time=TIPS_TIMES[str(row["time"])],
            size=int(row["size"]),
        )
        for row in rows
    ]


def load_tips_orders():
    """244 справжні чеки з набору seaborn "tips" -> list[Order].

    seaborn — сторонній пакет (pip install seaborn), тому імпорт усередині функції:
    main.py і тести працюють і без нього. Перший виклик качає дані з інтернету, далі — з кешу.
    """
    import seaborn as sns

    tips_df = sns.load_dataset("tips")
    return orders_from_tips(tips_df.to_dict("records"))


def to_order(raw):
    """RawOrder -> Order: день і прийом їжі обчислюються з мітки часу."""
    return Order(
        total_bill=raw.total_bill,
        tip=raw.tip,
        day=day_from_timestamp(raw.timestamp),
        time=meal_type_from_hour(raw.timestamp.hour),
        size=raw.size,
    )
