from pydantic import BaseModel

class Product(BaseModel):
    id: str
    nombre: str
    categoria: str
    precio: float
    en_stock: bool
    
class ProductOut(BaseModel):
      nombre: str
      categoria: str
      precio: float
      en_stock: bool
      
class ProductUpdate(BaseModel):
    nombre: str
    categoria: str
    precio: float
    en_stock: bool