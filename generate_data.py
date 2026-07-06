"""
generate_data.py
Creates a synthetic but realistic sales dataset (sales_data.csv) for the project.
Run this once before analysis.py
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

products = ["Laptop", "Smartphone", "Headphones", "Keyboard", "Monitor", "Mouse", "Tablet", "Printer"]
regions = ["North", "South", "East", "West"]
categories = {
    "Laptop": "Electronics", "Smartphone": "Electronics", "Tablet": "Electronics",
    "Headphones": "Accessories", "Keyboard": "Accessories", "Mouse": "Accessories",
    "Monitor": "Electronics", "Printer": "Office"
}
base_prices = {
    "Laptop": 55000, "Smartphone": 25000, "Headphones": 1500, "Keyboard": 900,
    "Monitor": 8000, "Mouse": 500, "Tablet": 18000, "Printer": 7000
}

start_date = datetime(2025, 1, 1)
rows = []
for i in range(1200):
    product = random.choice(products)
    region = random.choice(regions)
    date = start_date + timedelta(days=random.randint(0, 364))
    qty = random.randint(1, 10)
    price = base_prices[product] * random.uniform(0.9, 1.1)
    revenue = round(price * qty, 2)

    # inject some messy/missing data on purpose, for real cleaning practice
    if random.random() < 0.03:
        qty = np.nan
    if random.random() < 0.02:
        region = None

    rows.append({
        "order_id": 1000 + i,
        "date": date.strftime("%Y-%m-%d"),
        "product": product,
        "category": categories[product],
        "region": region,
        "quantity": qty,
        "unit_price": round(price, 2),
        "revenue": revenue
    })

df = pd.DataFrame(rows)
df.to_csv("sales_data.csv", index=False)
print(f"Generated sales_data.csv with {len(df)} rows.")
