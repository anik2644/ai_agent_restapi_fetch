from fastapi import FastAPI, HTTPException
from typing import List
from pydantic import BaseModel

# Initialize FastAPI app
app = FastAPI()


# Define the data model
class Product(BaseModel):
    id: int
    name: str
    price: float
    category: str
    stock: int


# Mock database of products
products_db = [
    {"id": 1, "name": "Product A", "price": 100.0, "category": "Electronics", "stock": 20},
    {"id": 2, "name": "Product B", "price": 200.0, "category": "Furniture", "stock": 15},
    {"id": 3, "name": "Product C", "price": 50.0, "category": "Electronics", "stock": 30},
    {"id": 4, "name": "Product D", "price": 150.0, "category": "Clothing", "stock": 10},
    {"id": 5, "name": "Product E", "price": 120.0, "category": "Clothing", "stock": 25},
]


# Endpoint 1: Get all products
@app.get("/products", response_model=List[Product])
async def get_all_products():
    return products_db


# Endpoint 2: Get product by ID
@app.get("/products/{product_id}", response_model=Product)
async def get_product_by_id(product_id: int):
    for product in products_db:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


# Endpoint 3: Create a new product
@app.post("/products", response_model=Product)
async def create_product(product: Product):
    # Check if the product ID already exists
    for existing_product in products_db:
        if existing_product["id"] == product.id:
            raise HTTPException(status_code=400, detail="Product ID already exists")

    # Add the new product to the mock database
    products_db.append(product.dict())
    return product




# Endpoint 5: Delete a product
@app.delete("/products/{product_id}", response_model=Product)
async def delete_product(product_id: int):
    for idx, product in enumerate(products_db):
        if product["id"] == product_id:
            deleted_product = products_db.pop(idx)
            return deleted_product
    raise HTTPException(status_code=404, detail="Product not found")




# Endpoint 4: Update an existing product's details
@app.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: int, updated_product: Product):
    for idx, product in enumerate(products_db):
        if product["id"] == product_id:
            products_db[idx] = updated_product.dict()
            return updated_product
    raise HTTPException(status_code=404, detail="Product not found")
