

import os

from camunda_orchestration_sdk import CamundaClient
from camunda_orchestration_sdk.models import (
    JobActivationRequest,
    JobCompletionRequest,
    JobCompletionRequestVariables,
)

from validate_product import validate_product
from update_inventory import update_inventory


# ==========================================
# CAMUNDA CONNECTION
# ==========================================

os.environ["CAMUNDA_REST_ADDRESS"] = "http://localhost:8080"
os.environ["CAMUNDA_AUTH_STRATEGY"] = "NONE"

client = CamundaClient()

print("Connecting to Camunda...")


# ==========================================
# PRODUCT VALIDATION WORKER
# ==========================================

print("\nChecking for product validation jobs...")

request = JobActivationRequest(
    type_="validate-product",
    timeout=30000,
    max_jobs_to_activate=1,
    worker="product-validation-worker",
)

result = client.activate_jobs(data=request)

if not result.jobs:
    print("No validation jobs available.")

else:
    for job in result.jobs:

        print("Processing validation job:", job.job_key)

        product = job.variables.additional_properties

        # Use the shared product validation function
        validation_result = validate_product(product)

        product_valid = validation_result["productValid"]
        errors = validation_result["validationErrors"]

        print("Product valid:", product_valid)
        print("Validation errors:", errors)

        # Send validation results to Camunda
        variables = JobCompletionRequestVariables()

        variables.additional_properties = {
            "productValid": product_valid,
            "validationErrors": errors,
        }

        completion = JobCompletionRequest(
            variables=variables
        )

        client.complete_job(
            job.job_key,
            data=completion
        )

        print("Validation job completed successfully!")


# ==========================================
# PRODUCT INVENTORY UPDATE WORKER
# ==========================================

print("\nChecking for inventory update jobs...")

inventory_request = JobActivationRequest(
    type_="update-product-inventory",
    timeout=30000,
    max_jobs_to_activate=1,
    worker="product-inventory-worker",
)

inventory_result = client.activate_jobs(
    data=inventory_request
)

if not inventory_result.jobs:
    print("No inventory update jobs available.")

else:
    for job in inventory_result.jobs:

        print("Processing inventory job:", job.job_key)

        # Retrieve validated product details
        product = job.variables.additional_properties

        # Save product to inventory.json
        update_result = update_inventory(product)

        # Send inventory results to Camunda
        variables = JobCompletionRequestVariables()

        variables.additional_properties = update_result

        completion = JobCompletionRequest(
            variables=variables
        )

        client.complete_job(
            job.job_key,
            data=completion
        )

        print("Inventory updated successfully!")
        print("Product:", product["productName"])
        print("Inventory job completed successfully!")


print("\nWorker execution finished.")
