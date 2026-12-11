"""Start here, before making requests. Reads a local JSON file."""

import json
from pathlib import Path

file_path = Path(__file__).resolve().parent / "data" / "products.json"
with file_path.open("r", encoding="utf-8") as file:
    data = json.load(file)

print("Shop:", data["shop"])
print("First item:", data["products"][0]["item"])
print("Records:", len(data["products"]))
