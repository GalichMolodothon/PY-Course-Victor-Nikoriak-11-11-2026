"""Звіт кафе: функції з уроку 8, тепер в окремому модулі."""
import sys
from collections import Counter

from prettytable import PrettyTable   # стороння бібліотека: pip install prettytable

from rules.rules import DAYS

# ANSI-коди: спецсимволи, які термінал розуміє як «зміни колір». Без бібліотек.
GREEN = "\033[32m"
RED = "\033[31m"
BOLD = "\033[1m"
RESET = "\033[0m"   # повернути звичайний колір — інакше пофарбується все далі


def paint(text, *codes):
    """Обгортає текст ANSI-кодами: paint("пт", GREEN, BOLD) → зелене жирне «пт»."""
    return "".join(codes) + str(text) + RESET


def count_by_day(orders):
    """Кількість чеків у кожен день."""
    return Counter(order.day for order in orders)


def revenue_by_day(orders):
    """Сума чеків за кожен день."""
    revenue = {}
    for order in orders:
        revenue[order.day] = revenue.get(order.day, 0) + order.total_bill
    return revenue


def best_day(revenue):
    """День з найбільшим виторгом."""
    best = None
    for day, amount in revenue.items():
        if best is None or amount > revenue[best]:
            best = day
    return best


def worst_day(revenue):
    """День з найменшим виторгом."""
    worst = None
    for day, amount in revenue.items():
        if worst is None or amount < revenue[worst]:
            worst = day
    return worst


def report_table(orders, color=False):
    """Таблиця по днях тижня: день, кількість чеків, виторг, середній чек.

    color=True — найкращий день зеленим, найгірший червоним (ANSI-коди).
    """
    counts = count_by_day(orders)
    revenue = revenue_by_day(orders)
    best, worst = best_day(revenue), worst_day(revenue)

    table = PrettyTable()
    table.field_names = ["День", "Чеків", "Виторг", "Середній чек"]    # назви стовпців
    for day in DAYS:                                                  # порядок днів — з rules
        if day in revenue:
            average = revenue[day] / counts[day]
            row = [day, counts[day], f"{revenue[day]:.2f}", f"{average:.2f}"]
            if color and day == best:
                row = [paint(cell, GREEN, BOLD) for cell in row]     # фарбуємо кожну клітинку
            elif color and day == worst and worst != best:
                row = [paint(cell, RED) for cell in row]
            table.add_row(row)                                        # один рядок
    table.align["День"] = "l"                                         # текст — ліворуч
    for column in ["Чеків", "Виторг", "Середній чек"]:
        table.align[column] = "r"                                     # числа — праворуч
    return table


def meal_table(orders, bar_width=20):
    """Таблиця за прийомом їжі: чеків, частка (зі смужкою), виторг, середній чек.

    Рядки — від найчастішого прийому їжі до найрідшого (Counter.most_common).
    Смужка █ — частка чеків: 50 % → половина з bar_width символів.
    """
    counts = Counter(order.time for order in orders)
    revenue = {}
    for order in orders:
        revenue[order.time] = revenue.get(order.time, 0) + order.total_bill

    table = PrettyTable()
    table.field_names = ["Прийом їжі", "Чеків", "Частка", "", "Виторг", "Середній чек"]
    for time, count in counts.most_common():
        share = count / len(orders)
        bar = "█" * round(share * bar_width)
        table.add_row([time, count, f"{share:.0%}", bar, f"{revenue[time]:.2f}", f"{revenue[time] / count:.2f}"])
    table.align = "r"                                                 # числа — праворуч
    table.align["Прийом їжі"] = "l"                                   # текст і смужка — ліворуч
    table.align[""] = "l"
    return table


def print_report(orders, color=None):
    """Друкує звіт кафе за списком чеків.

    color=None — визначити самому: колір лише тоді, коли вивід іде в термінал.
    При `python main.py > report.txt` чи в тестах isatty() дає False — і коди \\033[...m у текст не потрапляють.
    """
    if color is None:
        color = sys.stdout.isatty()
    best = best_day(revenue_by_day(orders))
    print(report_table(orders, color))
    print(meal_table(orders))
    print("Найкращий день:", paint(best, GREEN, BOLD) if color else best)


if __name__ == "__main__":
    from orders.orders import load_tips_orders

    orders = load_tips_orders()                    # 244 чеки з seaborn tips (урок 8)
    print(f"Набір seaborn tips, чеків: {len(orders)}")
    print_report(orders)
