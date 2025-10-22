from typing import List, Optional
from models import Product, ProductUpdate
from storage import load_products, save_products

# Inicializamos la DB desde archivo
PRODUCT_DB: List[Product] = load_products()

def get_all_products() -> List[Product]:
    return PRODUCT_DB

def get_product_by_id(product_id: str) -> Optional[Product]:
    for p in PRODUCT_DB:
        if p.id == product_id:
            return p
    return None

def create_product(new_product: Product) -> Product:
    if any(p.id.lower() == new_product.id.lower() for p in PRODUCT_DB):
        raise ValueError("Producto ya existe")
    PRODUCT_DB.append(new_product)
    save_products(PRODUCT_DB)
    return new_product

def update_product(product_id: str, updated: ProductUpdate) -> Product:
    for idx, p in enumerate(PRODUCT_DB):
        if p.id == product_id:
            PRODUCT_DB[idx].nombre = updated.nombre
            PRODUCT_DB[idx].categoria = updated.categoria
            PRODUCT_DB[idx].precio = updated.precio
            PRODUCT_DB[idx].en_stock = updated.en_stock
            save_products(PRODUCT_DB)
            return PRODUCT_DB[idx]
    raise ValueError("Producto no encontrado")

def delete_product(product_id: str):
    for idx, p in enumerate(PRODUCT_DB):
        if p.id == product_id:
            del PRODUCT_DB[idx]
            save_products(PRODUCT_DB)
            return
    raise ValueError("Producto no encontrado")

def filter_products(categoria: Optional[str] = None, precio: Optional[float] = None) -> List[Product]:
    filtered = PRODUCT_DB
    if categoria:
        filtered = [p for p in filtered if p.categoria.lower() == categoria.lower()]
    if precio is not None:
        filtered = [p for p in filtered if p.precio == precio]
    return filtered
