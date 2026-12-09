import json
from pathlib import Path
from datetime import datetime, timezone

INVENTORY_FILE = (
    Path(__file__).resolve().parent.parent / "inventory.json"
)


def update_inventory(product):

    if product.get("productValid") is not True:
        raise ValueError("Product must pass validation first.")

    producer_name = str(
        product.get("producerName") or ""
    ).strip()

    if not producer_name:
        raise ValueError("Producer name is required.")

    if INVENTORY_FILE.exists():
        with open(INVENTORY_FILE, "r", encoding="utf-8") as file:
            inventory = json.load(file)
    else:
        inventory = []

    product_record = {
        "producerName": producer_name,
        "productName": product["productName"],
        "productDescription": product.get(
            "productDescription", ""
        ),
        "price": float(product["price"]),
        "quantity": int(float(product["quantity"])),
        "productCategory": product.get(
            "productCategory", ""
        ),
        "expiryDate": product["expiryDate"],
        "updatedAt": datetime.now(
            timezone.utc
        ).isoformat()
    }

    inventory.append(product_record)

    with open(INVENTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)

    return {
        "inventoryUpdated": True,
        "productName": product_record["productName"],
        "producerName": producer_name
    }
