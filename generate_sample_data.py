"""
generate_sample_data.py
------------------------
Creates a realistic dummy sales dataset so we can build and test
the dashboard before plugging in real data.

Run this once:  python generate_sample_data.py
Output:         data/raw/sales_data.csv
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Reproducible randomness — same fake data every time we run it
np.random.seed(42)
random.seed(42)

# ---- Reference lists (edit these to fit your context) ----
REGIONS = ["North", "South", "East", "West", "Central"]
PRODUCTS = ["Laptop", "Smartphone", "Tablet", "Headphones", "Smartwatch", "Monitor"]
SALES_REPS = [
    "Aarav Sharma", "Priya Patel", "Rohan Mehta", "Sneha Iyer",
    "Vikram Rao", "Ananya Singh", "Karan Kapoor", "Diya Joshi"
]

# ---- Date range: last 12 months ----
START_DATE = datetime.today() - timedelta(days=365)
END_DATE = datetime.today()

def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)

def generate_rows(n=2000):
    rows = []
    for i in range(n):
        product = random.choice(PRODUCTS)

        # base price per product (so revenue looks realistic, not random noise)
        base_price = {
            "Laptop": 55000, "Smartphone": 25000, "Tablet": 18000,
            "Headphones": 3500, "Smartwatch": 6000, "Monitor": 12000
        }[product]

        quantity = random.randint(1, 5)
        # small random variation in unit price (discounts/negotiation)
        unit_price = round(base_price * random.uniform(0.9, 1.1), 2)
        revenue = round(unit_price * quantity, 2)

        row = {
            "order_id": f"ORD{i+1:05d}",
            "date": random_date(START_DATE, END_DATE).strftime("%Y-%m-%d"),
            "region": random.choice(REGIONS),
            "sales_rep": random.choice(SALES_REPS),
            "product": product,
            "quantity": quantity,
            "unit_price": unit_price,
            "revenue": revenue,
        }
        rows.append(row)
    return rows

if __name__ == "__main__":
    data = generate_rows(2000)
    df = pd.DataFrame(data)
    df = df.sort_values("date").reset_index(drop=True)

    output_path = "data/raw/sales_data.csv"
    df.to_csv(output_path, index=False)

    print(f"Generated {len(df)} rows -> {output_path}")
    print(df.head())
