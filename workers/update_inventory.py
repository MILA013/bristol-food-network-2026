
import json
from pathlib import Path
from datetime import datetime, timezone

INVENTORY_FILE = Path(__file__).resolve().parent.parent / "inventory.json"


def update_inventory(product):
    """Save a validated product to a local JSON inventory."""

    if product.get("productValid") is not True:
        raise ValueError("Product must pass validation first.")

    if INVENTORY_FILE.exists():
        with open(INVENTORY_FILE, "r", encoding="utf-8") as file:
            inventory = json.load(file)
    else:
        inventory = []

    product_record = {
        "productName": product["productName"],
        "productDescription": product.get("productDescription", ""),
        "price": product["price"],
        "quantity": product["quantity"],
        "productCategory": product.get("productCategory", ""),
        "expiryDate": product["expiryDate"],
        "updatedAt": datetime.now(timezone.utc).isoformat()
    }

    inventory.append(product_record)

    with open(INVENTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)

    return {
        "inventoryUpdated": True,
        "productName": product_record["productName"]
    }


if __name__ == "__main__":
    sample_product = {
        "productName": "Fresh Apples",
        "productDescription": "Locally grown apples",
        "price": 2.50,
        "quantity": 20,
        "productCategory": "fruits",
        "expiryDate": "2026-12-15",
        "productValid": True
    }

    print(update_inventory(sample_product))

