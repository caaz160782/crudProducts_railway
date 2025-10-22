from fastapi import FastAPI, Response, status,HTTPException,Query
from typing import List,Optional
from models import Product,ProductOut,ProductUpdate

app = FastAPI(title="CRUD  Products con FastAPI one File")

PRODUCT_DB: List[Product] = []

@app.get("/products")
def get_all_products(response: Response):
    try:
        if not PRODUCT_DB:
            response.status_code = status.HTTP_204_NO_CONTENT
            return []

        response.status_code = status.HTTP_200_OK
        return [ProductOut(**p.model_dump(exclude={"id"})) for p in PRODUCT_DB]

    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": f"Ocurrió un error interno: {str(e)}"}

@app.get("/product/{product_id}")
def get_product(product_id: str, response: Response):    
    try:
        for p in PRODUCT_DB:
            if p.id == product_id:
                response.status_code = status.HTTP_200_OK
                return ProductOut(**p.model_dump(exclude={"id"}))
        
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"error": "Producto no encontrado"}

    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": f"Ocurrió un error interno: {str(e)}"}


@app.post("/products")
def create_product(new_product: Product, response: Response):
    try:
        for p in PRODUCT_DB:
            if p.id.lower() == new_product.id.lower():
                response.status_code = status.HTTP_409_CONFLICT
                return {"error": "Ya existe un producto con ese ID"}            

        PRODUCT_DB.append(new_product)
        response.status_code = status.HTTP_201_CREATED
        return ProductOut(**new_product.model_dump(exclude={"id"}))

    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": f"Ocurrió un error interno: {str(e)}"}

@app.put("/products/{product_id}", response_model=ProductOut)
def update_product(product_id: str, updated_product: ProductUpdate):
    for idx, p in enumerate(PRODUCT_DB):
        if p.id == product_id:
            PRODUCT_DB[idx].nombre = updated_product.nombre
            PRODUCT_DB[idx].categoria = updated_product.categoria
            PRODUCT_DB[idx].precio = updated_product.precio
            PRODUCT_DB[idx].en_stock = updated_product.en_stock
            return ProductOut(**PRODUCT_DB[idx].model_dump(exclude={"id"}))

    raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: str):
    for idx, p in enumerate(PRODUCT_DB):
        if p.id == product_id:
            del PRODUCT_DB[idx]
            return  
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Producto no encontrado"
    )
    
@app.get("/products/filter", response_model=List[ProductOut])
def filter_products(
    categoria: Optional[str] = Query(None),
    precio: Optional[float] = Query(None)
):
    filtered = PRODUCT_DB

    if categoria is not None:
        filtered = [p for p in filtered if p.categoria.lower() == categoria.lower()]

    if precio is not None:
        filtered = [p for p in filtered if p.precio == precio]

    return [ProductOut(**p.model_dump(exclude={"id"})) for p in filtered]