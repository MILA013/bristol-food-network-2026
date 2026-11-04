# Operational BPMN – Functionality 2

## Multi-Vendor Order and Payment Management

## 1. Purpose

This folder contains the operational BPMN model for the Multi-Vendor Order and Payment Management functionality of the Bristol Regional Food Network Digital Marketplace.

## 2. Functionality Overview

This process allows customers to purchase products from one or multiple local food producers through a single digital marketplace.

The system coordinates customer orders, supplier responsibilities, payment processing and producer settlement information.

## 3. Main Process Activities

The proposed process includes:

1. Customer browses available products.
2. Customer selects products from one or more producers.
3. Customer proceeds to checkout.
4. System validates product availability.
5. System creates the customer order.
6. System separates order items according to their producers.
7. System calculates the total order value.
8. System calculates the network's 5% commission.
9. Payment is processed through a sandbox or mock payment service.
10. System records the payment result.
11. Relevant producers receive their order information.
12. Producer settlement information is recorded.
13. Customer receives order confirmation.

## 4. Main Participants

- Customer.
- Digital Marketplace.
- Local food producers.
- Network administrator.
- External payment provider.

## 5. Important Business Rules

- Customers may purchase from multiple producers.
- Each producer must receive information about their relevant order items.
- The network commission is 5%.
- Producer settlement information should be recorded.
- Orders should respect the case study's minimum 48-hour lead time.
- Payment development must use a sandbox or mock service, not real financial transactions.

## 6. Exceptions and Alternative Paths

The model should consider:

- Product becoming unavailable during checkout.
- Invalid order information.
- Payment failure.
- Payment service unavailable.
- Order cancellation.
- Incorrect supplier allocation.
- Failed order confirmation.

## 7. BPMN Modelling Requirements

The diagram should identify:

- Pools and lanes.
- Start and end events.
- User tasks and service tasks.
- Exclusive or parallel gateways where appropriate.
- Sequence flows.
- Message flows between participants.
- Payment success and failure paths.
- Relevant error and exception handling.

## 8. Model Status

**Status:** Pending group development and review.

The group will create the detailed operational BPMN diagram after confirming the functionality scope with the module team.

## 9. Evidence

Add the completed operational BPMN diagram to this folder.
