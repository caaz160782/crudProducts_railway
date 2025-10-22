import json
from typing import List
from models import Product
import os

FILE_PATH = "products.json"

def load_products() -> List[Product]:
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            return [Product(**p) for p in data]
        except json.JSONDecodeError:
            return []

def save_products(products: List[Product]):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump([p.model_dump() for p in products], f, indent=2)