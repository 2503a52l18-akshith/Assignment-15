# Lab 15 – Task 4: Online Food Ordering API
# ---------------------------------------------------------------
# Objective:
# • Build a RESTful API simulating an online food ordering system
# • Implement CRUD-like endpoints for orders and a menu
# • Provide clear inline comments and JSON responses
# ---------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict

# Initialize FastAPI app
app = FastAPI(
    title="Online Food Ordering API",
    description="A simple backend simulation for an online food ordering platform.",
    version="1.0"
)

# ---------------------------------------------------------------
# Data Models
# ---------------------------------------------------------------
class Dish(BaseModel):
    """Represents a menu item."""
    id: int
    name: str
    price: float

class Order(BaseModel):
    """Represents an order."""
    id: int
    items: List[int]  # List of Dish IDs
    total: float
    status: str = "Pending"

# In-memory data structures
menu_db: Dict[int, Dish] = {
    1: Dish(id=1, name="Margherita Pizza", price=299.0),
    2: Dish(id=2, name="Veg Burger", price=149.0),
    3: Dish(id=3, name="Pasta Alfredo", price=249.0),
}

orders_db: Dict[int, dict] = {}

# ---------------------------------------------------------------
# GET /menu → List available dishes
# ---------------------------------------------------------------
@app.get("/menu", summary="List available dishes")
def get_menu():
    """Retrieve all available dishes from the menu."""
    return {"menu": list(menu_db.values())}

# ---------------------------------------------------------------
# POST /order → Place a new order
# ---------------------------------------------------------------
@app.post("/order", summary="Place a new order")
def place_order(order: Order):
    """Create a new food order."""
    if order.id in orders_db:
        raise HTTPException(status_code=400, detail="Order ID already exists")
    # Validate dish IDs and calculate total
    total = 0
    for dish_id in order.items:
        if dish_id not in menu_db:
            raise HTTPException(status_code=404, detail=f"Dish ID {dish_id} not found")
        total += menu_db[dish_id].price
    order.total = total
    orders_db[order.id] = order.dict()
    return {"message": "Order placed successfully", "order": order}

# ---------------------------------------------------------------
# GET /order/{id} → Track order status
# ---------------------------------------------------------------
@app.get("/order/{id}", summary="Track order status")
def get_order(id: int):
    """Retrieve details and current status of a specific order."""
    if id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders_db[id]

# ---------------------------------------------------------------
# PUT /order/{id} → Update an existing order
# ---------------------------------------------------------------
@app.put("/order/{id}", summary="Update existing order")
def update_order(id: int, updated_order: Order):
    """Modify an existing order (e.g., change items)."""
    if id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    # Recalculate total
    total = 0
    for dish_id in updated_order.items:
        if dish_id not in menu_db:
            raise HTTPException(status_code=404, detail=f"Dish ID {dish_id} not found")
        total += menu_db[dish_id].price
    updated_order.total = total
    orders_db[id] = updated_order.dict()
    return {"message": "Order updated successfully", "order": updated_order}

# ---------------------------------------------------------------
# DELETE /order/{id} → Cancel an order
# ---------------------------------------------------------------
@app.delete("/order/{id}", summary="Cancel an order")
def cancel_order(id: int):
    """Cancel an order by removing it from the database."""
    if id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    del orders_db[id]
    return {"message": f"Order with ID {id} cancelled successfully"}
from fastapi.testclient import TestClient
from food_ordering_api import app

client = TestClient(app)

def test_add_order():
    response = client.post("/order", json={"id": 1, "items": [1, 2], "total": 0, "status": "Pending"})
    assert response.status_code == 200
    assert response.json()["order"]["total"] == 448.0  # 299 + 149

def test_get_order():
    response = client.get("/order/1")
    assert response.status_code == 200
    assert response.json()["status"] == "Pending"

def test_update_order():
    response = client.put("/order/1", json={"id": 1, "items": [3], "total": 0, "status": "Pending"})
    assert response.status_code == 200
    assert response.json()["order"]["total"] == 249.0  # Only pasta
