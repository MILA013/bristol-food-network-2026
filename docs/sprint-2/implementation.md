# Sprint 2 – Technical Implementation

## Bristol Regional Food Network – Digital Marketplace

## 1. Introduction

Sprint 2 focuses on transforming the business process models developed during Sprint 1 into executable workflows using Camunda 8, Docker and Python.

The two selected business functionalities are:

- Product and Inventory Management
- Multi-Vendor Order and Payment Management

This document describes the technical implementation of the digital marketplace prototype.

## 2. Development Environment

| Technology | Purpose |
|---|---|
| Camunda 8 | Business process orchestration |
| Camunda Desktop Modeler | BPMN modelling and form development |
| Docker Desktop | Local runtime environment |
| Python | Automated service task implementation |
| Camunda Operate | Process monitoring |
| Camunda Tasklist | Human task interaction |
| JSON | Persistent prototype inventory storage |
| Visual Studio Code | Software development |
| GitHub | Version control and team collaboration |

## 3. Product and Inventory Management

The Product and Inventory Management process enables local producers to submit product information, validate product details and update the marketplace inventory.

### 3.1 BPMN Process Implementation

The executable workflow consists of the following activities:

1. Start the product submission process.
2. Submit Product Details.
3. Validate Product Details.
4. Evaluate the validation result using an exclusive gateway.
5. Update Product Inventory if the submitted information is valid.
6. Request Product Corrections if the submitted information is invalid.
7. Resubmit corrected product details.
8. Complete the process following a successful inventory update.

The correction pathway allows producers to resolve validation errors without starting a new process instance.

### 3.2 Product Submission Form

The Camunda form collects:

- Product name
- Product description
- Available quantity
- Product price
- Product category
- Expiry date

The form is linked to the product submission and correction user tasks.

## 4. Python Implementation

### 4.1 Camunda Worker

File: `workers/camunda_worker.py`

The Camunda worker connects to the local orchestration runtime and processes service task jobs.

Two job types are implemented:

- `validate-product`
- `update-product-inventory`

The worker retrieves process variables, executes the relevant business logic and returns the results to Camunda.

### 4.2 Product Validation

File: `workers/validate_product.py`

The validation module checks the submitted product information before allowing an inventory update.

The validation rules include:

- Required product information.
- Valid numerical price.
- Price greater than zero.
- Valid whole-number quantity.
- Required expiry date.
- Valid expiry date format.
- Rejection of expired products.

The validation module returns two process variables:

- `productValid`
- `validationErrors`

The exclusive gateway uses the productValid variable to determine whether the process should continue or request corrections.

The business rule concerning zero inventory quantity requires further clarification.

### 4.3 Inventory Update

File: `workers/update_inventory.py`

The inventory update module stores validated product information in `inventory.json`.

Each product record contains:

- Product name
- Product description
- Product price
- Available quantity
- Product category
- Expiry date
- Update timestamp

Following a successful update, the worker returns `inventoryUpdated = true`.

JSON storage was selected as a lightweight persistence mechanism for the prototype.

## 5. Docker and Camunda Integration

Docker Desktop provides the local environment required to execute Camunda workflows.

The Docker Compose configuration is located in the `camunda-runtime` directory.

The runtime provides access to:

- Camunda Operate: http://localhost:8080/operate
- Camunda Tasklist: http://localhost:8080/tasklist

Camunda Operate enables developers to monitor process execution, inspect process variables and verify workflow completion.

Camunda Tasklist enables users to interact with human tasks and submit or correct product information.

## 6. Error Handling

The BPMN process includes an exclusive gateway that separates successful and unsuccessful validation outcomes.

Invalid products are redirected to the Request Product Corrections task.

Following correction, the producer resubmits the product information for further validation.

An expiry date validation defect was identified during testing. The defect was addressed by modifying the Camunda worker to use the shared validation module.

Subsequent testing confirmed that expired products were rejected.

## 7. Implementation Evidence

Evidence is stored in the following directory:

`evidence/sprint-2/`

The evidence demonstrates:

- Successful BPMN execution.
- Inventory persistence.
- Python worker execution.
- Invalid product correction pathway.
- Product correction and resubmission.
- Successful inventory update following correction.
- Expired product rejection.

## 8. Multi-Vendor Order and Payment Management

The second business functionality focuses on supporting customer orders involving products from multiple local producers.

The intended functionality includes:

- Customer order submission.
- Product availability verification.
- Order total calculation.
- Payment processing.
- Separation of orders by producer.
- Calculation of the marketplace's 5% commission.
- Inventory updates.
- Order confirmation.

Implementation and testing of this functionality are ongoing. This section will be updated following integration of the remaining team contributions.

## 9. Implementation Status

| Component | Status |
|---|---|
| Docker environment | Operational |
| Camunda runtime | Operational |
| Product submission form | Implemented |
| Product validation worker | Implemented |
| Inventory update worker | Implemented |
| Successful product pathway | Tested |
| Invalid product pathway | Tested |
| Product correction loop | Tested |
| Expiry date validation | Tested after defect correction |
| Regression testing | Pending |
| Inventory test data cleanup | Pending |
| Multi-Vendor Order and Payment Management | In progress |

## 10. Conclusion

The Product and Inventory Management implementation demonstrates successful integration between BPMN workflows, human tasks, automated Python workers and persistent inventory storage.

The prototype supports product submission, automated validation, correction of invalid information and inventory updates.

Further regression testing, data cleanup and integration of the second business functionality are required before final acceptance.