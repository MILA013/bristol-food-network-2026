from datetime import date
import math


def validate_product(product):

    errors = []

    # Validate producer name
    if not str(product.get("producerName") or "").strip():
        errors.append("Producer name is required.")

    # Validate product name
    if not str(product.get("productName") or "").strip():
        errors.append("Product name is required.")

    # Validate price
    try:
        price = float(product.get("price"))

        if not math.isfinite(price) or price <= 0:
            errors.append("Price must be greater than zero.")

    except (ValueError, TypeError):
        errors.append("Invalid product price.")

    # Validate quantity
    try:
        quantity = float(product.get("quantity"))

        if quantity < 0 or not quantity.is_integer():
            errors.append(
                "Quantity must be a non-negative whole number."
            )

    except (ValueError, TypeError):
        errors.append("Invalid product quantity.")

    # Validate expiry date
    expiry = product.get("expiryDate")

    if not expiry:
        errors.append("Expiry date is required.")

    else:
        try:
            expiry_date = date.fromisoformat(
                str(expiry)[:10]
            )

            if expiry_date < date.today():
                errors.append("Product has expired.")

        except (ValueError, TypeError):
            errors.append("Invalid expiry date.")

    # Return validation results
    return {
        "productValid": len(errors) == 0,
        "validationErrors": errors
    }
