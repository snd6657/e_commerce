from fastapi import FastAPI, Response
from pydantic import BaseModel
from typing import Optional, Dict

app = FastAPI(title="E-Commerce Product API")

class Product(BaseModel):
    id: int
    name: str
    price: float
    discounted_price: Optional[float] = None
    internal_retailer_details: str

class ProductPublic(BaseModel):
    id: int
    name: str
    price: float

products_db: Dict[int, Product] = {}

@app.get("/")
def home():
    return {"message": "Welcome to the E-Commerce Platform!"}

@app.post("/products/", response_model=ProductPublic)
def create_product(product: Product):
    if product.id in products_db:
        return Response("Product with this ID already exists!", status_code=400)
    products_db[product.id] = product
    return product

@app.get("/products/", response_model=Dict[int, ProductPublic])
def get_all_products():
    return {pid: ProductPublic(**p.dict()) for pid, p in products_db.items()}
