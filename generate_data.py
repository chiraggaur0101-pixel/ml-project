"""Generate a realistic sample dataset of campus canteen sales (prices in INR).

Replace data/canteen_sales.csv with your real data to analyse it instead.
Required columns: order_id, date, time, item, category, price, quantity, payment_method
"""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

random.seed(42)

MENU = {
    # item: (category, price, popularity weight)
    "Samosa": ("Snacks", 15, 10),
    "Veg Sandwich": ("Snacks", 40, 7),
    "Maggi": ("Snacks", 40, 8),
    "Chole Bhature": ("Meals", 70, 7),
    "Rajma Chawal": ("Meals", 60, 6),
    "Veg Thali": ("Meals", 90, 6),
    "Paneer Paratha": ("Meals", 50, 6),
    "Masala Chai": ("Beverages", 10, 12),
    "Cold Coffee": ("Beverages", 40, 6),
    "Lassi": ("Beverages", 30, 5),
    "Cold Drink": ("Beverages", 20, 5),
    "Gulab Jamun": ("Desserts", 25, 3),
    "Ice Cream": ("Desserts", 30, 4),
}
PAYMENTS = ["UPI", "Cash", "Card"]
PAY_WEIGHTS = [60, 30, 10]
# hour of day -> relative footfall
HOURS = {8: 4, 9: 6, 10: 7, 11: 8, 12: 14, 13: 16, 14: 9, 15: 7, 16: 6, 17: 3}
DAYS = 180
START = date(2025, 7, 1)


def main():
    rows, order_id = [], 1000
    items = list(MENU)
    weights = [MENU[i][2] for i in items]
    for d in range(DAYS):
        day = START + timedelta(days=d)
        if day.weekday() == 6:  # canteen closed on Sundays
            continue
        base = 90 if day.weekday() < 5 else 45  # Saturday is quieter
        orders = int(random.gauss(base, 10))
        for _ in range(max(orders, 10)):
            hour = random.choices(list(HOURS), weights=list(HOURS.values()))[0]
            minute = random.randint(0, 59)
            item = random.choices(items, weights=weights)[0]
            cat, price, _w = MENU[item]
            order_id += 1
            rows.append({
                "order_id": order_id,
                "date": day.isoformat(),
                "time": f"{hour:02d}:{minute:02d}",
                "item": item,
                "category": cat,
                "price": price,
                "quantity": random.choices([1, 2, 3], weights=[70, 22, 8])[0],
                "payment_method": random.choices(PAYMENTS, weights=PAY_WEIGHTS)[0],
            })
    out = Path(__file__).resolve().parent.parent / "data" / "canteen_sales.csv"
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"Wrote {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
