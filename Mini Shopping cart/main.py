from fastapi import FastAPI, HTTPException
from cart import add_to_cart, get_cart_total
import math

app = FastAPI()

# Sample product data
products = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Headphones", "price": 199.49},
    {"id": 3, "name": "Mouse", "price": 49.95},
]

# GET /products/
@app.get("/products/")
def list_products():
    return products

# POST /cart/add?product_id=1&qty=2
@app.post("/cart/add")
def add_item_to_cart(product_id: int, qty: int):
    try:
        # Find product
        product = next((p for p in products if p["id"] == product_id), None)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        # Add to cart
        add_to_cart(product, qty)
        return {"message": f"{qty} x {product['name']} added to cart"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# GET /cart/checkout
@app.get("/cart/checkout")
def checkout():
    try:
        total = get_cart_total()
        return {"total": f"${math.ceil(total * 100) / 100:.2f}"} # round to 2 decimal places
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



