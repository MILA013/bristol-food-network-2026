\# Bristol Regional Food Network – Digital Marketplace



Distributed and Enterprise Software Development (UFCFTR-30-3)  

Academic Year 2026/27



\## Project Overview



The Bristol Regional Food Network Digital Marketplace connects local food producers with customers through an integrated business process management system.



The prototype uses Camunda 8, BPMN, i\* modelling, Python, Docker and HTTP service integration.



\## Core Functionalities



\### 1. Product and Inventory Management



\- Product submission and validation.

\- Producer identification.

\- Expiry date validation.

\- Invalid product correction.

\- Persistent inventory storage.



\### 2. Multi-Vendor Order and Payment Management



\- Customer order submission and validation.

\- Multi-vendor purchasing.

\- Simulated payment API integration.

\- Failed payment recovery.

\- Automatic 5% commission calculation.

\- Individual producer settlement calculation.

\- Automatic stock deduction.

\- Order confirmation generation.



\## Business Analysis



\- \[Business Analysis](docs/business-analysis.md)

\- \[Stakeholder Analysis](docs/stakeholder-analysis.md)

\- \[Functionality Selection](docs/functionality-selection.md)



\## Project Management



\- \[Product Backlog](project-management/product-backlog.md)

\- \[Sprint 1 Plan](project-management/sprint-1-plan.md)

\- \[Sprint 2 Plan](project-management/sprint-2-plan.md)

\- \[Sprint 3 Plan](project-management/sprint-3-plan.md)



\## Business Process Models



\- \[Strategic BPMN](models/strategic-bpmn/bristol-food-network-strategic.bpmn)

\- \[i\* Strategic Dependency](models/i-star/strategic-dependency/bristol-food-network-strategic-dependency.drawio)

\- \[i\* Strategic Rationale](models/i-star/strategic-rationale/bristol-food-network-strategic-rationale.drawio)

\- \[Product and Inventory BPMN](product-inventory-management.bpmn)

\- \[Order and Payment BPMN](order-payment-management.bpmn)



\## Implementation



\- \[Camunda Forms](forms/)

\- \[Python Workers](workers/)

\- \[Payment API](services/payment\_api.py)

\- \[Docker Configuration](camunda-runtime/)

\- \[Python Dependencies](requirements.txt)



\## Sprint Documentation



\### Sprint 2



\- \[Implementation](docs/sprint-2/implementation.md)

\- \[Testing](docs/sprint-2/testing.md)

\- \[Sprint Review](docs/sprint-2/sprint-review.md)

\- \[Docker Setup](docs/sprint-2/docker-setup.md)

\- \[Known Issues](docs/sprint-2/known-issues.md)



\### Sprint 3



\- \[Final Implementation, Integration and Evaluation](docs/sprint-3/implementation.md)



\## Testing Evidence



\[View execution screenshots and process variable evidence](evidence/sprint-2/)



Testing covers successful execution, invalid input correction, expired products, payment failure, payment recovery, multi-vendor settlement, inventory deduction and HTTP payment integration.



\## Technologies



\- Camunda 8

\- Camunda Desktop Modeler

\- BPMN 2.0

\- i\* modelling

\- Python 3

\- Docker Desktop

\- REST API

\- JSON

\- Git and GitHub



\## Project Status



Both core business processes have been implemented and functionally tested in the local Camunda environment.



This project is an academic prototype. Payments and producer settlements are simulated, and inventory is stored locally using JSON. Production deployment would require additional security, database transaction management and reliability improvements.

