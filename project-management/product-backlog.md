# Product Backlog

## Project
Bristol Regional Food Network – Digital Marketplace

## 1. Purpose

This product backlog identifies the initial features and requirements proposed for the Digital Marketplace. It will be reviewed and prioritised by the project group.

## 2. Product Backlog Items

| ID | User Story | Priority |
|---|---|---|
| PB01 | As a producer, I want to create a product listing so customers can view my products. | High |
| PB02 | As a producer, I want to edit product information so listings remain accurate. | High |
| PB03 | As a producer, I want to update seasonal availability so customers can see current stock. | High |
| PB04 | As a customer, I want to browse product categories so I can discover local food. | High |
| PB05 | As a customer, I want to search for products so I can find specific items. | Medium |
| PB06 | As a customer, I want to place an order from one producer. | High |
| PB07 | As a customer, I want to order from multiple producers in one checkout. | High |
| PB08 | As the network, I want order items allocated to the correct producers. | High |
| PB09 | As the network, I want to calculate a 5% commission on transactions. | High |
| PB10 | As a producer, I want to view settlement information. | Medium |
| PB11 | As a customer, I want to view product origin and food safety information. | Medium |
| PB12 | As a customer, I want to receive information about surplus produce discounts. | Low |

## Acceptance Criteria

### PB01 — Create Product Listing

- A registered and approved producer can create a product listing.
- The producer can enter the product name, description, price and available quantity.
- Required information must be provided before the listing is saved.
- The saved product listing becomes available for customers to view.
- 
- ### PB02 — Edit Product Information

- A registered and approved producer can edit their own product listings.
- The producer can update product names, descriptions, prices and available quantities.
- The system validates required information before saving changes.
- Updated product information is displayed to customers.
- Producers cannot edit listings belonging to other producers.

- ### PB03 — Update Seasonal Availability

- An approved producer can update the availability of their own products.
- The producer can mark a product as available, unavailable or seasonal.
- The producer can update the quantity of stock available.
- Customers can see the latest product availability.
- Products marked as unavailable cannot be ordered.
- The system prevents customers from ordering quantities greater than the available stock.

  ### PB04 — Browse Product Categories

- Customers can view the available product categories.
- Customers can select a category to browse its products.
- Each product displays its name, price and availability.
- Only active and available products appear in the category listings.
- Customers can open a product listing to view more information.
- If a category has no available products, the system displays an appropriate message.

- ### PB05 — Search for Products

- Customers can search for products using keywords.
- The system displays products matching the search term.
- Search results show product names, prices and availability.
- Customers can open a product from the search results.
- If no products match, an appropriate message is displayed.

### PB06 — Place Single-Vendor Orders

- Customers can select products from one producer.
- Customers can specify the quantity of each product.
- The system calculates the total order cost.
- Customers can review their order before confirming it.
- The system checks product availability before accepting an order.
- Customers receive an order confirmation after successful checkout.

### PB07 — Place Multi-Vendor Orders

- Customers can add products from multiple producers to one basket.
- The system identifies which producer supplies each product.
- Customers can review all products before checkout.
- The system calculates the combined order total.
- The system creates producer-specific order allocations.
- Customers receive confirmation after successful checkout.

### PB08 — Allocate Orders to Producers

- The system identifies the producer responsible for each ordered product.
- Products from multi-vendor orders are allocated to the correct producers.
- Each producer can view their assigned order items.
- Producers cannot access orders belonging to other producers.
- The system records the status of each producer's order allocation.

### PB09 — Calculate 5% Commission

- The system calculates a 5% commission on eligible transactions.
- The commission amount is calculated accurately.
- The system records the commission associated with each transaction.
- The producer's settlement amount reflects the commission deduction.
- Administrators can view commission records.

### PB10 — View Producer Settlement Information

- Producers can view their settlement records.
- Settlement information includes relevant order payments.
- The system displays commission deductions.
- The system calculates the amount payable to each producer.
- Settlement records identify the relevant weekly settlement period.
- Producers cannot access other producers' settlement information

- ### PB11 — View Product Origin and Food Safety Information

- Customers can view the origin of each product.
- Product listings display the producer's name and farm location.
- Relevant products display harvest dates.
- Allergen information is available where applicable.
- Best-before information is displayed where applicable.
- Producers can update the food safety information for their own products.

### PB12 — Receive Surplus Produce Discounts

- Producers can identify products with surplus stock.
- Producers can apply discounts to surplus products.
- Customers can view discounted surplus products.
- Discounted products display their updated prices.
- Customers can see relevant surplus produce notifications.
- The system prevents customers from ordering more than the available surplus stock.
  
## 3. Initial Sprint Considerations

The group should consider the following activities when planning development:

- Analyse the major business processes.
- Identify stakeholders and their responsibilities.
- Develop the strategic BPMN model.
- Propose and agree two major functionalities.
- Develop the required i* and operational BPMN models.
- Implement executable business processes using Camunda.

## 4. Backlog Management

The backlog should be updated as requirements become clearer.

The group should:
- Review and agree priorities.
- Assign tasks to group members.
- Add acceptance criteria to individual backlog items.
- Record completed work through GitHub commits.
- Update the backlog when requirements change.

## 5. Review Status

**Status:** Initial draft – pending group review and agreement.

The priorities in this document are proposed starting points and should be confirmed by the group.
