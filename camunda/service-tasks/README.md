# Camunda Service Tasks

## 1. Purpose

This folder will contain service task implementations used by the Camunda processes for the Bristol Regional Food Network Digital Marketplace.

## 2. Planned Service Tasks

### Product and Inventory Management

- Validate product information.
- Save or update product records.
- Check available stock.
- Update inventory quantities.

### Multi-Vendor Order and Payment Management

- Validate order details.
- Group order items by producer.
- Calculate order totals.
- Calculate the network's 5% commission.
- Submit payment requests to a sandbox or mock payment service.
- Record payment results.
- Create producer settlement records.

## 3. Implementation Considerations

- Service tasks should be connected to executable BPMN processes.
- Business logic should be implemented and tested.
- Process variables should be clearly defined.
- External payment calls must use a sandbox or mock service.
- Failures should be handled through suitable error paths.

## 4. Development Status

**Status:** Planned – implementation pending.

Add source files, configuration and tests as implementation develops.
