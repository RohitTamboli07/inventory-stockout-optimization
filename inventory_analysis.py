import csv
import random
from datetime import date, timedelta

random.seed(42)

products = []
for product_id in range(1, 501):
    category = random.choice(["Electronics", "Home", "Apparel", "Sports", "Beauty", "Groceries"])
    unit_cost = round(random.uniform(5, 250), 2)
    lead_time_days = random.randint(3, 14)
    safety_stock_days = random.randint(2, 7)
    products.append((product_id, f"Product_{product_id}", category, unit_cost, lead_time_days, safety_stock_days))

start_date = date(2024, 1, 1)
end_date = date(2026, 6, 30)

days = (end_date - start_date).days + 1

with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "product_name", "category", "unit_cost", "lead_time_days", "safety_stock_days"])
    writer.writerows(products)

with open("data/sales_transactions.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["transaction_id", "product_id", "transaction_date", "qty_sold", "revenue", "warehouse"])
    transaction_id = 1
    for current_date in [start_date + timedelta(days=i) for i in range(days)]:
        for product in products:
            if random.random() < 0.55:
                qty_sold = random.randint(0, 8)
                if qty_sold > 0:
                    revenue = round(qty_sold * product[3] * random.uniform(0.8, 1.25), 2)
                    writer.writerow([transaction_id, product[0], current_date, qty_sold, revenue, random.choice(["WH1", "WH2", "WH3"])])
                    transaction_id += 1

with open("data/inventory_movements.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["movement_id", "product_id", "movement_date", "opening_stock", "received_qty", "sold_qty", "closing_stock", "warehouse"])
    movement_id = 1
    for current_date in [start_date + timedelta(days=i) for i in range(days)]:
        for product in products:
            opening_stock = random.randint(20, 120)
            received_qty = random.randint(0, 40) if random.random() < 0.3 else 0
            sold_qty = random.randint(0, 20)
            closing_stock = max(0, opening_stock + received_qty - sold_qty)
            writer.writerow([movement_id, product[0], current_date, opening_stock, received_qty, sold_qty, closing_stock, random.choice(["WH1", "WH2", "WH3"])])
            movement_id += 1

print("Generated large synthetic datasets in data/ folder.")
