from fastapi import FastAPI, HTTPException
from typing import List, Optional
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
    brand: str
    description: str
    sku: str
    weight: float
    dimensions: str
    color: str
    material: str
    rating: float
    discount: float
    release_date: str
    warranty: str
    supplier: str
    tags: List[str]

# Mock database of products
products_db = [
    {"id": 1, "name": "Smartphone X", "price": 999.99, "category": "Electronics", "stock": 50, "brand": "TechX", "description": "Latest 5G smartphone with AMOLED display and powerful processor.", "sku": "TX12345", "weight": 0.5, "dimensions": "6.1 x 2.8 x 0.3 inches", "color": "Black", "material": "Aluminum, Glass", "rating": 4.7, "discount": 0.1, "release_date": "2022-11-01", "warranty": "2 years", "supplier": "TechX Corp", "tags": ["smartphone", "5G", "AMOLED"]},
    {"id": 2, "name": "4K LED TV", "price": 499.99, "category": "Electronics", "stock": 30, "brand": "VisionPro", "description": "65-inch 4K UHD LED TV with HDR support.", "sku": "VP56789", "weight": 15.0, "dimensions": "57.1 x 33.1 x 3.1 inches", "color": "Black", "material": "Plastic, Glass", "rating": 4.5, "discount": 0.05, "release_date": "2021-06-15", "warranty": "1 year", "supplier": "VisionPro Inc.", "tags": ["TV", "4K", "HDR"]},
    {"id": 3, "name": "Wireless Headphones", "price": 89.99, "category": "Electronics", "stock": 120, "brand": "SoundPro", "description": "Noise-cancelling Bluetooth headphones with 20-hour battery life.", "sku": "SP78901", "weight": 0.3, "dimensions": "7.5 x 7 x 3 inches", "color": "White", "material": "Plastic, Leather", "rating": 4.2, "discount": 0.15, "release_date": "2022-02-10", "warranty": "1 year", "supplier": "SoundPro Audio", "tags": ["headphones", "Bluetooth", "noise-canceling"]},
    {"id": 4, "name": "Ergonomic Office Chair", "price": 149.99, "category": "Furniture", "stock": 25, "brand": "ComfortEase", "description": "Adjustable ergonomic chair with lumbar support.", "sku": "CE11223", "weight": 18.5, "dimensions": "25 x 25 x 40 inches", "color": "Gray", "material": "Mesh, Steel", "rating": 4.6, "discount": 0.1, "release_date": "2020-08-20", "warranty": "2 years", "supplier": "ComfortEase Ltd.", "tags": ["chair", "ergonomic", "office"]},
    {"id": 5, "name": "Dining Table Set", "price": 349.99, "category": "Furniture", "stock": 15, "brand": "HomeEssentials", "description": "Modern 6-piece dining table set with wooden finish.", "sku": "HE33456", "weight": 50.0, "dimensions": "60 x 36 x 30 inches (Table), 18 x 18 x 38 inches (Chairs)", "color": "Walnut", "material": "Wood, Fabric", "rating": 4.3, "discount": 0.2, "release_date": "2021-12-05", "warranty": "3 years", "supplier": "HomeEssentials Furniture", "tags": ["furniture", "dining", "table set"]},
    {"id": 6, "name": "Leather Wallet", "price": 49.99, "category": "Accessories", "stock": 100, "brand": "LuxCraft", "description": "Genuine leather wallet with multiple card slots and coin pocket.", "sku": "LC56789", "weight": 0.2, "dimensions": "4.5 x 3.5 x 0.5 inches", "color": "Brown", "material": "Genuine Leather", "rating": 4.8, "discount": 0.05, "release_date": "2021-04-12", "warranty": "1 year", "supplier": "LuxCraft Ltd.", "tags": ["wallet", "leather", "accessories"]},
    {"id": 7, "name": "Men's Running Shoes", "price": 59.99, "category": "Clothing", "stock": 75, "brand": "RunFast", "description": "Lightweight and breathable running shoes with superior grip.", "sku": "RF12345", "weight": 0.9, "dimensions": "11 x 7 x 4 inches", "color": "Blue", "material": "Mesh, Rubber", "rating": 4.5, "discount": 0.1, "release_date": "2021-09-18", "warranty": "1 year", "supplier": "RunFast Sports", "tags": ["shoes", "running", "sports"]},
    {"id": 8, "name": "Cotton Bed Sheet Set", "price": 39.99, "category": "Home", "stock": 200, "brand": "SleepWell", "description": "Soft and breathable 4-piece cotton bed sheet set.", "sku": "SW67890", "weight": 2.0, "dimensions": "90 x 102 inches (King Size)", "color": "White", "material": "Cotton", "rating": 4.7, "discount": 0.12, "release_date": "2020-05-15", "warranty": "6 months", "supplier": "SleepWell Textiles", "tags": ["bed sheet", "cotton", "home"]},
    {"id": 9, "name": "Stainless Steel Cookware Set", "price": 199.99, "category": "Kitchen", "stock": 50, "brand": "ChefPro", "description": "Durable 10-piece cookware set with non-stick coating.", "sku": "CP11223", "weight": 12.5, "dimensions": "Various", "color": "Silver", "material": "Stainless Steel", "rating": 4.4, "discount": 0.08, "release_date": "2021-10-30", "warranty": "5 years", "supplier": "ChefPro Inc.", "tags": ["cookware", "kitchen", "stainless steel"]},
    {"id": 10, "name": "Smartwatch Series 5", "price": 249.99, "category": "Electronics", "stock": 60, "brand": "SmartLife", "description": "Smartwatch with heart rate monitor, GPS, and sleep tracking.", "sku": "SL98765", "weight": 0.4, "dimensions": "1.7 x 1.7 x 0.4 inches", "color": "Black", "material": "Aluminum", "rating": 4.6, "discount": 0.1, "release_date": "2021-11-20", "warranty": "2 years", "supplier": "SmartLife Technologies", "tags": ["smartwatch", "fitness", "GPS"]},
    {"id": 11, "name": "Digital Camera", "price": 599.99, "category": "Electronics", "stock": 20, "brand": "PhotoMaster", "description": "24MP digital camera with 4K video recording capabilities.", "sku": "PM54321", "weight": 1.5, "dimensions": "5.5 x 3.6 x 3.2 inches", "color": "Black", "material": "Plastic", "rating": 4.3, "discount": 0.05, "release_date": "2021-03-12", "warranty": "2 years", "supplier": "PhotoMaster Inc.", "tags": ["camera", "4K", "photography"]},
]


# Endpoint 1: Get all products
@app.get("/products", response_model=List[Product])
async def get_all_products():
    return products_db


# Endpoint 6: Get products within a price range
@app.get("/products/price_range")
async def get_products_by_price(min_price: float = 0.0, max_price: float = 1000.0):
    # Debug print to check if values are passed correctly
    print(f"min_price: {min_price}, max_price: {max_price}")

    # Filter products by price range
    filtered_products = [product for product in products_db if min_price <= product["price"] <= max_price]

    if not filtered_products:
        raise HTTPException(status_code=404, detail=f"No products found in price range ${min_price} - ${max_price}")

    return filtered_products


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


# Endpoint 4: Get products by category
@app.get("/products/category/{category}", response_model=List[Product])
async def get_products_by_category(category: str):
    filtered_products = [product for product in products_db if product["category"].lower() == category.lower()]
    if not filtered_products:
        raise HTTPException(status_code=404, detail=f"No products found in category {category}")
    return filtered_products


# Endpoint 5: Get products by rating
@app.get("/products/rating/{rating}", response_model=List[Product])
async def get_products_by_rating(rating: float):
    filtered_products = [product for product in products_db if product["rating"] >= rating]
    if not filtered_products:
        raise HTTPException(status_code=404, detail=f"No products found with rating >= {rating}")
    return filtered_products





# Endpoint 7: Get products by tags
@app.get("/products/tags/{tag}", response_model=List[Product])
async def get_products_by_tag(tag: str):
    filtered_products = [product for product in products_db if tag.lower() in [t.lower() for t in product["tags"]]]
    if not filtered_products:
        raise HTTPException(status_code=404, detail=f"No products found with tag {tag}")
    return filtered_products


# Endpoint 8: Update a product by ID
@app.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: int, updated_product: Product):
    for product in products_db:
        if product["id"] == product_id:
            product.update(updated_product.dict())
            return product
    raise HTTPException(status_code=404, detail="Product not found")


# Endpoint 9: Delete a product by ID
@app.delete("/products/{product_id}")
async def delete_product(product_id: int):
    for product in products_db:
        if product["id"] == product_id:
            products_db.remove(product)
            return {"message": f"Product {product_id} has been deleted."}
    raise HTTPException(status_code=404, detail="Product not found")
