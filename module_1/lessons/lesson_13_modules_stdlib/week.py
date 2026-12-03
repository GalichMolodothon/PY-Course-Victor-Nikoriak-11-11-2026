import sys
from datetime import datetime
from datetime import timedelta

from orders import generate_raw_orders, in_month, to_order
from report import print_report

def main(args):
    if len(args) != 2:
        print("Використання: python week.py РІК МІСЯЦЬ ДЕНЬ, наприклад: python main.py 2024-07-15")
        return
    start = datetime.strptime(args[1], "%Y-%m-%d")
    end = start + timedelta(days=7)
    raw_orders = generate_raw_orders(2000, seed=42)
    orders = [to_order(raw) for raw in raw_orders if start <= raw.timestamp < end]
    last_day = end - timedelta(days=1)
    print(f"Звіт кафе: тиждень з {start.date()} до {last_day.date()}, чеків: {len(orders)}")
    print_report(orders)


if __name__ == "__main__":
    main(sys.argv)
