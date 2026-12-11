import json
from urllib.request import urlopen

API_URL = "http://127.0.0.1:8000/products"
with urlopen(API_URL, timeout=5) as r:
    status = r.status
    data = json.load(r)
print("Status:", status)

products = data["products"]
print("Shop:", data["shop"])
print("Records:", len(products))

total = 0
for row in products:
    price = row["price_ngn"]
    qty = row["quantity"]
    total += price * qty
print(f"Total: NGN {total:,}")

with open("sales_report.txt", "w", encoding="utf-8") as f:
    f.write(f"Shop: {data['shop']}\n")
    f.write(f"Records: {len(products)}\n")
    f.write(f"Total: NGN {total:,}\n")
print("Saved: sales_report.txt")


low_stock = []
for row in products:
    if row["quantity"] <= 2:
        low_stock.append(row["item"])
message = "Low stock: " + ", ".join(low_stock)
print(message)
