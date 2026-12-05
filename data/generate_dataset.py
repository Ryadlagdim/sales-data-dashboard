"""Generate a reproducible synthetic e-commerce dataset (CSV)."""

import csv
import random
from datetime import date, timedelta

CHANNELS = ["Web", "Mobile App", "Store"]
SEGMENTS = ["Consumer", "Business"]
PRODUCTS = ["Basic Plan", "Pro Plan", "Enterprise Plan", "Add-on Support", "Training"]
PRICES = {"Basic Plan": 29, "Pro Plan": 79, "Enterprise Plan": 249,
          "Add-on Support": 19, "Training": 149}


def generate(rows=3000, seed=7, path="data/subscriptions.csv"):
    rng = random.Random(seed)
    start = date(2025, 1, 1)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["sale_id", "date", "channel", "segment", "product", "quantity", "unit_price"])
        for i in range(1, rows + 1):
            product = rng.choices(PRODUCTS, weights=[35, 30, 10, 15, 10])[0]
            day = start + timedelta(days=rng.randint(0, 364))
            writer.writerow([
                f"S-{i:05d}", day.isoformat(), rng.choice(CHANNELS),
                rng.choice(SEGMENTS), product, rng.randint(1, 5), PRICES[product],
            ])
    print(f"wrote {rows} rows to {path}")


if __name__ == "__main__":
    generate()
