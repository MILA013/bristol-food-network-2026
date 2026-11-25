# Sprint 2 – Testing and Evaluation

## Bristol Regional Food Network – Digital Marketplace

## 1. Introduction

Testing was conducted to evaluate the functionality and reliability of the Product and Inventory Management process implemented using Camunda 8 and Python.

The testing activities focused on successful process execution, automated validation, inventory persistence, error handling and product correction.

## 2. Testing Objectives

- Verify successful product submission.
- Verify automated product validation.
- Verify exclusive gateway decisions.
- Confirm persistent inventory storage.
- Verify rejection of invalid product information.
- Test product correction and resubmission.
- Verify rejection of expired products.

## 3. Testing Environment

- Camunda 8
- Camunda Desktop Modeler
- Docker Desktop
- Camunda Operate
- Camunda Tasklist
- Python
- Visual Studio Code
- JSON inventory storage

## 4. Functional Test Cases

### TC01 – Successful Product Submission

Test data:

- Product: Fresh Apples
- Quantity: 50
- Price: £2.50
- Category: Fruits
- Expiry date: 30/11/2026

Expected result:

The product passes validation and is added to the inventory.

Actual result:

The product was successfully validated and stored. The BPMN process reached its completion event.

Status: PASS

### TC02 – Inventory Persistence

Expected result:

Validated product information is stored in inventory.json.

Actual result:

The product record was successfully stored with its product details and update timestamp.

Status: PASS

### TC03 – Python Worker Integration

Test data:

- Product: Fresh Strawberries
- Quantity: 40
- Price: £3.50
- Category: Fruits
- Expiry date: 30/11/2026

Expected result:

The validation and inventory update workers execute successfully.

Actual result:

Both workers completed their assigned jobs successfully, and the product was added to the inventory.

Status: PASS

### TC04 – Invalid Product Validation

Test data:

- Product: Fresh Bananas
- Quantity: 0
- Price: £0.00

Expected result:

The product fails validation and is redirected to the Request Product Corrections task.

Actual result:

The original validation worker rejected the invalid quantity and price. No inventory update job was activated.

Status: PASS (original worker version)

### TC05 – Product Correction and Resubmission

Corrected test data:

- Product: Fresh Bananas
- Quantity: 30
- Price: £1.50

Expected result:

The corrected product passes validation and is added to the inventory.

Actual result:

The process returned to Submit Product Details with the corrected information. Following resubmission, the validation and inventory update workers completed successfully.

Status: PASS (original worker version)

### TC06 – Initial Expiry Date Validation

Test data:

- Product: Fresh Carrots
- Quantity: 25
- Price: £2.00
- Intended expiry date: 20/11/2026

Expected result:

The expired product is rejected.

Actual result:

The product was incorrectly accepted and added to the inventory.

Status: FAIL

Identified defect:

The Camunda worker contained separate validation logic that did not use the expiry date checks implemented in validate_product.py.

Corrective action:

The worker was modified to use the shared validation function.

### TC07 – Expiry Date Retest

Test data:

- Product: Fresh Spinach
- Quantity: 20
- Price: £2.50
- Category: Vegetables
- Expiry date: 20/11/2026

Expected result:

The expired product is rejected before the inventory update task.

Actual result:

The worker returned:

- Product valid: False
- Validation errors: Expiry date cannot be in the past.
- No inventory update jobs available.

Status: PASS

## 5. Test Results Summary

| Test ID | Description | Result |
|---|---|---|
| TC01 | Successful product submission | PASS |
| TC02 | Inventory persistence | PASS |
| TC03 | Python worker integration | PASS |
| TC04 | Invalid product validation | PASS - original version |
| TC05 | Correction and resubmission | PASS - original version |
| TC06 | Initial expiry validation | FAIL |
| TC07 | Expiry validation retest | PASS |

## 6. Testing Evidence

### 6.1 Successful BPMN Execution

![Successful execution](../../evidence/sprint-2/01-successful-execution.jpeg)

### 6.2 Inventory Persistence

![Inventory storage](../../evidence/sprint-2/02-inventory-storage.jpeg)

### 6.3 Python Worker Execution

![Python workers](../../evidence/sprint-2/03-validation-and-inventory-workers.jpeg)

### 6.4 Invalid Product Correction Pathway

![Correction pathway](../../evidence/sprint-2/04-correction-pathway.jpeg)

### 6.5 Product Correction and Resubmission

![Correction resubmission](../../evidence/sprint-2/05-correction-resubmission.jpeg)

### 6.6 Successful Correction

![Successful correction](../../evidence/sprint-2/06-successful-correction.jpeg)

### 6.7 Expired Product Rejection

![Expiry validation](../../evidence/sprint-2/07-expired-product-validation.jpeg)

## 7. Outstanding Testing

- Confirm the business rule for zero inventory quantity.
- Repeat successful product validation using the updated worker.
- Repeat invalid quantity and price tests independently.
- Test missing and incorrectly formatted expiry dates.
- Test duplicate product submissions.
- Remove the incorrectly accepted Fresh Carrots test record.
- Complete testing of Multi-Vendor Order and Payment Management.

## 8. Evaluation

The testing activities demonstrated successful integration between Camunda BPMN processes, human tasks, automated Python workers and persistent inventory storage.

An expiry date validation defect was identified and corrected during testing. The successful retest demonstrated the effectiveness of centralising the validation logic.

The correction and resubmission pathway also demonstrated that producers could resolve invalid product information without restarting the entire business process.

## 9. Conclusion

The Product and Inventory Management process demonstrated its core functionality through practical testing.

Further regression testing is required following the validation worker modification.

Testing results for Multi-Vendor Order and Payment Management will be added following completion and integration of the remaining team contributions.