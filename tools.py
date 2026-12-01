
from langchain.tools import tool
from pydantic import BaseModel, Field, ConfigDict
import random
import time

MENU = {
    "chicken biryani": {
        "price": 180,
        "stock": 10
    },
    "paneer fried rice": {
        "price": 150,
        "stock": 8
    },
    "veg fried rice": {
        "price": 120,
        "stock": 15
    }
}

class SearchMenuInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    query: str = Field(
        min_length=2,
        description="Food item to search for"
    )

class AvailabilityInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    item_name: str = Field(
        min_length=2,
        description="Name of the food item"
    )
    quantity: int = Field(
        gt=0,
        description="Number of items requested"
    )

@tool(args_schema=SearchMenuInput)
def search_menu(query: str):
    """Search the restaurant menu for matching food items."""
    # if random.random() < 0.7:
    #     raise ConnectionError("Restaurant service is unavailable")
    time.sleep(10)
    results = []
    for item_name, details in MENU.items():
        if query.lower() in item_name.lower():
            results.append({
                "item_name": item_name,
                "price": details["price"]
            })
    if not results:
        return {
            "success": False,
            "error": "No matching food items found"
        }
    return {
        "success": True,
        "results": results
    }

@tool(args_schema=AvailabilityInput)
def check_availability(item_name: str, quantity: int):
    """Check whether the requested quantity of a food item is available."""

    item_name = item_name.lower()
    if item_name not in MENU:
        return {
            "success": False,
            "error": "Food item not found"
        }
    available_stock = MENU[item_name]["stock"]
    if quantity > available_stock:
        return {
            "success": False,
            "error": "Insufficient stock",
            "available_quantity": available_stock
        }
    return {
        "success": True,
        "item_name": item_name,
        "requested_quantity": quantity,
        "available_quantity": available_stock
    }
