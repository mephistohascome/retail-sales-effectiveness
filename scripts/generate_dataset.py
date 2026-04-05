from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path
import random

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_CSV = DATA_DIR / "retail_transactions_nov_dec_2025.csv"

SEED = 42
random.seed(SEED)
np.random.seed(SEED)


REGIONS = {
    "West": {
        "states": [("California", "Los Angeles"), ("Washington", "Seattle"), ("Arizona", "Phoenix")],
        "sales_multiplier": 1.12,
        "discount_bias": 0.02,
    },
    "East": {
        "states": [("New York", "New York City"), ("Massachusetts", "Boston"), ("Pennsylvania", "Philadelphia")],
        "sales_multiplier": 1.08,
        "discount_bias": 0.01,
    },
    "Central": {
        "states": [("Texas", "Dallas"), ("Illinois", "Chicago"), ("Colorado", "Denver")],
        "sales_multiplier": 1.0,
        "discount_bias": 0.03,
    },
    "South": {
        "states": [("Florida", "Miami"), ("Georgia", "Atlanta"), ("North Carolina", "Charlotte")],
        "sales_multiplier": 0.96,
        "discount_bias": 0.05,
    },
}

SEGMENTS = {
    "Consumer": {"sales_multiplier": 0.95, "base_margin": 0.23},
    "Corporate": {"sales_multiplier": 1.08, "base_margin": 0.28},
    "Home Office": {"sales_multiplier": 1.0, "base_margin": 0.25},
}

CATEGORIES = {
    "Technology": {
        "subcategories": ["Phones", "Accessories", "Copiers", "Machines"],
        "price_range": (120, 1400),
        "base_margin": 0.31,
        "discount_cap": 0.30,
    },
    "Office Supplies": {
        "subcategories": ["Binders", "Paper", "Storage", "Appliances"],
        "price_range": (15, 350),
        "base_margin": 0.24,
        "discount_cap": 0.35,
    },
    "Furniture": {
        "subcategories": ["Chairs", "Tables", "Bookcases", "Furnishings"],
        "price_range": (80, 1100),
        "base_margin": 0.18,
        "discount_cap": 0.40,
    },
}


def random_date(start: datetime, end: datetime) -> datetime:
    span = (end - start).days
    return start + timedelta(days=random.randint(0, span))


def build_transactions(rows: int = 5000) -> pd.DataFrame:
    start_date = datetime(2025, 11, 1)
    end_date = datetime(2025, 12, 31)
    records = []

    for idx in range(1, rows + 1):
        region = random.choice(list(REGIONS))
        state, city = random.choice(REGIONS[region]["states"])
        category = random.choices(
            population=list(CATEGORIES),
            weights=[0.34, 0.38, 0.28],
            k=1,
        )[0]
        subcategory = random.choice(CATEGORIES[category]["subcategories"])
        segment = random.choices(
            population=list(SEGMENTS),
            weights=[0.52, 0.28, 0.20],
            k=1,
        )[0]

        order_date = random_date(start_date, end_date)
        quantity = random.choices([1, 2, 3, 4, 5, 6, 7], weights=[12, 18, 21, 18, 14, 10, 7], k=1)[0]
        unit_price = round(random.uniform(*CATEGORIES[category]["price_range"]), 2)

        seasonal_uplift = 1.08 if order_date.month == 12 else 1.0
        weekend_uplift = 1.03 if order_date.weekday() >= 5 else 1.0
        gross_sales = unit_price * quantity

        base_discount = np.clip(
            np.random.normal(0.13 + REGIONS[region]["discount_bias"], 0.06),
            0.0,
            CATEGORIES[category]["discount_cap"],
        )
        if category == "Furniture" and segment == "Consumer":
            base_discount += 0.03
        discount_rate = round(float(np.clip(base_discount, 0.0, CATEGORIES[category]["discount_cap"])), 3)
        discount_amount = round(gross_sales * discount_rate, 2)

        realized_sales = gross_sales * REGIONS[region]["sales_multiplier"] * SEGMENTS[segment]["sales_multiplier"]
        net_sales = round(realized_sales * seasonal_uplift * weekend_uplift - discount_amount, 2)

        effective_margin = (
            CATEGORIES[category]["base_margin"]
            + SEGMENTS[segment]["base_margin"]
            - 0.22
            - (discount_rate * 0.48)
            + np.random.normal(0.0, 0.025)
        )
        effective_margin = float(np.clip(effective_margin, -0.08, 0.42))
        profit = round(net_sales * effective_margin, 2)
        cost = round(net_sales - profit, 2)
        shipping_cost = round(max(6.0, quantity * random.uniform(2.5, 8.0)), 2)

        records.append(
            {
                "transaction_id": f"TXN{idx:05d}",
                "order_date": order_date.date().isoformat(),
                "region": region,
                "state": state,
                "city": city,
                "segment": segment,
                "category": category,
                "subcategory": subcategory,
                "quantity": quantity,
                "unit_price": unit_price,
                "gross_sales": round(gross_sales, 2),
                "discount_rate": discount_rate,
                "discount_amount": discount_amount,
                "net_sales": net_sales,
                "cost": cost,
                "profit": profit,
                "shipping_cost": shipping_cost,
                "profit_margin": round(profit / net_sales, 4) if net_sales else 0.0,
            }
        )

    df = pd.DataFrame(records).sort_values(["order_date", "transaction_id"]).reset_index(drop=True)
    return df


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df = build_transactions()
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Generated {len(df)} transactions at {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
