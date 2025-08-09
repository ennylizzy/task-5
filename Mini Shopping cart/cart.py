import json
import os

CART_FILE = "cart.json"

# Load cart data
def load_cart():
    if not os.path.exists(CART_FILE):
        return []
    with open(CART_FILE, "r") as f:
        return json.load(f)

# Save cart data
def save_cart(cart):
    with open(CART_FILE, "w") as f:
        json.dump(cart, f, indent=4)

# Add item to cart
def add_to_cart(product, qty):
    cart = load_cart()

    # Check if item already in cart
    for item in cart:
        if item["id"] == product["id"]:
            item["qty"] += qty
            save_cart(cart)
            return

    # Add new item
    cart.append({
        "id": product["id"],
        "name": product["name"],
        "price": product["price"],
        "qty": qty
    })
    save_cart(cart)

# Calculate total
def get_cart_total():
    cart = load_cart()
    total = sum(item["price"] * item["qty"] for item in cart)
    return total


