
import os
import json
import time
from pathlib import Path
from datetime import date, datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from urllib.request import Request, urlopen

from camunda_orchestration_sdk import CamundaClient
from camunda_orchestration_sdk.models import (
    JobActivationRequest,
    JobCompletionRequest,
    JobCompletionRequestVariables
)

os.environ["CAMUNDA_REST_ADDRESS"] = "http://localhost:8080"
os.environ["CAMUNDA_AUTH_STRATEGY"] = "NONE"

client = CamundaClient()

ROOT = Path(__file__).resolve().parent.parent
INVENTORY_FILE = ROOT / "inventory.json"

PAYMENT_API_URL = os.getenv(
    "PAYMENT_API_URL",
    "http://127.0.0.1:5001/payments"
)


# Money calculation
def money(value):
    return float(
        Decimal(str(value)).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )
    )


# Load inventory
def load_inventory():
    if INVENTORY_FILE.exists():
        with open(
            INVENTORY_FILE, "r", encoding="utf-8"
        ) as file:
            return json.load(file)

    return []


# Automatic stock deduction
def deduct_stock(data, job_key):

    if data.get("paymentSuccessful") is not True:
        raise ValueError(
            "Payment must succeed before stock deduction."
        )

    inventory = load_inventory()
    deduction_id = str(job_key)

    if not data.get("orderItems"):
        raise ValueError("No order items found.")

    # Prevent duplicate deductions
    if any(
        deduction_id in product.get(
            "processedDeductions", []
        )
        for product in inventory
    ):
        print("Stock already deducted for this job.")

        return {
            "stockDeducted": True,
            "duplicateDeductionPrevented": True
        }

    requested = {}

    for item in data["orderItems"]:

        key = (
            item["productName"].strip().lower(),
            item.get(
                "producerName", "Unassigned Producer"
            )
        )

        requested[key] = (
            requested.get(key, 0)
            + int(item["quantity"])
        )

    updates = []

    # Check all products before modifying inventory
    for (name, producer), quantity in requested.items():

        matches = [
            product for product in inventory
            if product["productName"].strip().lower()
            == name
            and product.get(
                "producerName", "Unassigned Producer"
            ) == producer
        ]

        if len(matches) != 1:
            raise ValueError(
                f"Product unavailable or ambiguous: {name}"
            )

        product = matches[0]

        expiry = date.fromisoformat(
            str(product["expiryDate"])[:10]
        )

        if expiry < date.today():
            raise ValueError(
                f"Product has expired: {name}"
            )

        if quantity <= 0:
            raise ValueError(
                f"Invalid order quantity: {name}"
            )

        if int(product["quantity"]) < quantity:
            raise ValueError(
                f"Insufficient stock for {name}"
            )

        updates.append((product, quantity))

    stock_updates = []

    # Deduct purchased quantities
    for product, quantity in updates:

        previous = int(product["quantity"])

        product["quantity"] = previous - quantity

        product["updatedAt"] = datetime.now(
            timezone.utc
        ).isoformat()

        product.setdefault(
            "processedDeductions", []
        ).append(deduction_id)

        stock_updates.append({
            "productName": product["productName"],
            "producerName": product.get(
                "producerName", "Unassigned Producer"
            ),
            "previousQuantity": previous,
            "deductedQuantity": quantity,
            "remainingQuantity": product["quantity"]
        })

    # Save updated inventory atomically
    temporary_file = INVENTORY_FILE.with_suffix(".tmp")

    with open(
        temporary_file, "w", encoding="utf-8"
    ) as file:
        json.dump(inventory, file, indent=4)

    os.replace(temporary_file, INVENTORY_FILE)

    print("\nStock deducted successfully!")

    for update in stock_updates:
        print(
            f"{update['productName']}: "
            f"{update['previousQuantity']} -> "
            f"{update['remainingQuantity']}"
        )

    return {
        "stockDeducted": True,
        "stockUpdates": stock_updates,
        "duplicateDeductionPrevented": False
    }


# 1. Validate Customer Order
def validate_order(data):

    errors = []
    order_items = []
    total = 0
    inventory = load_inventory()

    if not str(
        data.get("customerName") or ""
    ).strip():
        errors.append("Customer name is required.")

    email = str(data.get("customerEmail") or "")

    if "@" not in email:
        errors.append(
            "Valid customer email is required."
        )

    if data.get("paymentMethod") not in [
        "debit_card",
        "credit_card",
        "paypal"
    ]:
        errors.append("Invalid payment method.")

    requested = [
        (
            data.get("productName"),
            data.get("orderQuantity")
        )
    ]

    if data.get("secondProductName") or data.get(
        "secondProductQuantity"
    ):
        requested.append(
            (
                data.get("secondProductName"),
                data.get("secondProductQuantity")
            )
        )

    reserved = {}

    for name, quantity in requested:

        if not name:
            errors.append("Product name is required.")
            continue

        try:
            quantity = float(quantity)

            if quantity <= 0 or not quantity.is_integer():
                raise ValueError()

            quantity = int(quantity)

        except (ValueError, TypeError):
            errors.append(
                f"Invalid quantity for {name}."
            )
            continue

        matches = [
            product for product in inventory
            if str(
                product.get("productName", "")
            ).strip().lower()
            == str(name).strip().lower()
        ]

        if len(matches) != 1:
            errors.append(
                f"Product unavailable or ambiguous: {name}."
            )
            continue

        product = matches[0]

        try:
            expiry = date.fromisoformat(
                str(product["expiryDate"])[:10]
            )

            if expiry < date.today():
                errors.append(f"{name} has expired.")
                continue

        except (ValueError, KeyError):
            errors.append(
                f"Invalid expiry date for {name}."
            )
            continue

        key = str(name).strip().lower()

        requested_quantity = (
            reserved.get(key, 0) + quantity
        )

        if requested_quantity > int(product["quantity"]):
            errors.append(
                f"Insufficient stock for {name}."
            )
            continue

        reserved[key] = requested_quantity

        price = float(product["price"])
        subtotal = money(price * quantity)
        total += subtotal

        order_items.append({
            "productName": product["productName"],
            "quantity": quantity,
            "price": price,
            "subtotal": subtotal,
            "producerName": product.get(
                "producerName", "Unassigned Producer"
            )
        })

    return {
        "orderValid": len(errors) == 0,
        "orderErrors": errors,
        "orderItems": order_items,
        "orderTotal": money(total)
    }


# 2. Confirm Order
def confirm_order(data):

    return {
        "orderConfirmed": True,
        "orderStatus": "Awaiting Payment"
    }


# 3. Process Payment using separate HTTP API
def process_payment(data):

    payload = {
        "amount": data.get("orderTotal"),
        "paymentMethod": data.get("paymentMethod"),
        "paymentResult": data.get("paymentResult")
    }

    request = Request(
        PAYMENT_API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        method="POST"
    )

    print("\nConnecting to Payment API...", flush=True)
    print("Payment request:", payload, flush=True)

    # Send HTTP request to payment service
    with urlopen(request, timeout=10) as response:

        result = json.loads(
            response.read().decode("utf-8")
        )

    successful = result["paymentSuccessful"]

    if not isinstance(successful, bool):
        raise ValueError("Invalid payment API response.")

    print("Payment API response:", result, flush=True)

    return {
        "paymentSuccessful": successful,
        "paymentStatus": result["paymentStatus"],
        "transactionId": result["transactionId"],
        "paymentProvider": result["provider"],
        "paymentCurrency": result["currency"],
        "paymentAmount": result["amount"],
        "orderStatus": (
            "Payment Successful"
            if successful else "Payment Failed"
        )
    }


# 4. Calculate Commission
def calculate_commission(data):

    total = Decimal(
        str(data.get("orderTotal", 0))
    )

    commission = money(
        total * Decimal("0.05")
    )

    return {
        "commissionRate": 5,
        "commissionAmount": commission,
        "producerAmount": money(
            total - Decimal(str(commission))
        )
    }


# 5. Settle Producer Payments
def settle_payments(data):

    if data.get("paymentSuccessful") is not True:
        raise ValueError(
            "Cannot settle an unsuccessful payment."
        )

    settlements = {}

    for item in data.get("orderItems", []):

        producer = item.get(
            "producerName", "Unassigned Producer"
        )

        settlements[producer] = (
            settlements.get(producer, Decimal("0"))
            + Decimal(str(item["subtotal"]))
        )

    producer_payments = []

    remaining_commission = Decimal(
        str(data["commissionAmount"])
    )

    producer_entries = list(settlements.items())

    for index, (producer, amount) in enumerate(
        producer_entries
    ):

        # Allocate any rounding difference to
        # the final producer.
        if index == len(producer_entries) - 1:
            commission = remaining_commission

        else:
            commission = min(
                remaining_commission,
                Decimal(str(
                    money(amount * Decimal("0.05"))
                ))
            )

        remaining_commission -= commission

        producer_payments.append({
            "producerName": producer,
            "grossAmount": money(amount),
            "commission": money(commission),
            "netAmount": money(amount - commission)
        })

    return {
        "settlementSuccessful": True,
        "settlementStatus": "Simulated",
        "producerPayments": producer_payments
    }


# 6. Send Order Confirmation
def send_confirmation(data):

    if data.get("stockDeducted") is not True:
        raise ValueError(
            "Inventory must be updated before confirmation."
        )

    message = (
        f"Thank you, {data.get('customerName')}. "
        f"Your order of "
        f"£{data.get('orderTotal', 0):.2f} "
        "has been successfully processed."
    )

    print(message)

    return {
        "confirmationGenerated": True,
        "confirmationMessage": message,
        "orderStatus": "Completed"
    }


# Camunda service task handlers
HANDLERS = {
    "validate-order": validate_order,
    "confirm-order": confirm_order,
    "process-payment": process_payment,
    "calculate-commission": calculate_commission,
    "settle-payments": settle_payments,
    "send-confirmation": send_confirmation
}


# Main worker
def run_worker():

    print("Order and Payment Worker Started")
    print("Connected to local Camunda runtime")
    print("Automatic stock deduction enabled")
    print("HTTP Payment API integration enabled")
    print("Payment API:", PAYMENT_API_URL)

    while True:

        for job_type, handler in HANDLERS.items():

            request = JobActivationRequest(
                type_=job_type,
                timeout=30000,
                max_jobs_to_activate=1,
                worker="order-payment-worker"
            )

            result = client.activate_jobs(data=request)

            for job in result.jobs:

                print(f"\nProcessing: {job_type}")

                try:

                    data = job.variables.additional_properties

                    output = handler(data)

                    # Update inventory after successful
                    # payment and during producer settlement.
                    if job_type == "settle-payments":

                        stock_result = deduct_stock(
                            data,
                            job.job_key
                        )

                        output.update(stock_result)

                    variables = (
                        JobCompletionRequestVariables()
                    )

                    variables.additional_properties = output

                    completion = JobCompletionRequest(
                        variables=variables
                    )

                    client.complete_job(
                        job.job_key,
                        data=completion
                    )

                    print("Result:", output)
                    print("Job completed successfully.")

                except Exception as error:

                    print("Job processing error:", error)

        time.sleep(1)


if __name__ == "__main__":

    try:
        run_worker()

    except KeyboardInterrupt:
        print("\nWorker stopped.")
