
from datetime import date


def validate_product(product):
    """Validate a producer's product information."""
    errors = []

    name = str(product.get("productName") or "").strip()

    if not name:
        errors.append("Product name is required.")

    try:
        price = float(product.get("price"))
        if price <= 0:
            errors.append("Price must be greater than zero.")
    except (TypeError, ValueError):
        errors.append("A valid price is required.")

    try:
        quantity = float(product.get("quantity"))
        if quantity < 0 or not quantity.is_integer():
            errors.append("Quantity must be a non-negative whole number.")
    except (TypeError, ValueError):
        errors.append("A valid quantity is required.")

    expiry = product.get("expiryDate")

    if not expiry:
        errors.append("Expiry date is required.")
    else:
        try:
            expiry_date = date.fromisoformat(str(expiry)[:10])
            if expiry_date < date.today():
                errors.append("Expiry date cannot be in the past.")
        except ValueError:
            errors.append("Expiry date is invalid.")

    return {
        "productValid": len(errors) == 0,
        "validationErrors": errors
    }


if __name__ == "__main__":
    sample_product = {
        "productName": "Fresh Apples",
        "price": 2.50,
        "quantity": 20,
        "expiryDate": "2026-12-15"
    }

    print(validate_product(sample_product))
