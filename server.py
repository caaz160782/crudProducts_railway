from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from models import Product, ProductOut, ProductUpdate
import crud

app = FastAPI(title="CRUD Products con FastAPI")

@app.get("/products", response_model=List[ProductOut])
def read_products():
    return [ProductOut(**p.model_dump(exclude={"id"})) for p in crud.get_all_products()]

@app.get("/product/{product_id}", response_model=ProductOut)
def read_product(product_id: str):
    product = crud.get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return ProductOut(**product.model_dump(exclude={"id"}))

@app.post("/products", response_model=ProductOut, status_code=201)
def add_product(new_product: Product):
    try:
        p = crud.create_product(new_product)
        return ProductOut(**p.model_dump(exclude={"id"}))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@app.put("/products/{product_id}", response_model=ProductOut)
def update_product(product_id: str, updated_product: ProductUpdate):
    try:
        p = crud.update_product(product_id, updated_product)
        return ProductOut(**p.model_dump(exclude={"id"}))
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: str):
    try:
        crud.delete_product(product_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/products/filter", response_model=List[ProductOut])
def filter_products(
    categoria: Optional[str] = Query(None),
    precio: Optional[float] = Query(None)
):
    products = crud.filter_products(categoria, precio)
    return [ProductOut(**p.model_dump(exclude={"id"})) for p in products]
