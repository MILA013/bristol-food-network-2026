\# Sprint 3 – Final Implementation and Integration



\## 1. Sprint Objective



The objective of Sprint 3 was to extend the Bristol Regional Food Network prototype into an integrated, executable digital marketplace using Camunda, BPMN, Python workers and a simulated payment API.



\## 2. Implemented Functionalities



\### Product and Inventory Management



\- Producer product submission through Camunda Forms.

\- Automated product validation.

\- Invalid product correction and resubmission.

\- Expiry date validation.

\- Persistent inventory storage using JSON.

\- Producer identification and stock management.



\### Multi-Vendor Order and Payment Management



\- Customer order submission.

\- Automated order and stock validation.

\- Invalid order correction.

\- Multi-vendor purchasing.

\- HTTP payment API integration.

\- Failed payment handling and retry.

\- Automatic 5% platform commission calculation.

\- Simulated individual producer settlements.

\- Automatic inventory deduction following successful payment.

\- Order confirmation generation.



\## 3. Technical Integration



Camunda orchestrates the business processes through BPMN models. User tasks collect information through Camunda Forms, while Python workers execute automated business logic.



Process variables transfer information between tasks and determine gateway decisions.



A separate Python HTTP payment service simulates successful and unsuccessful transactions and returns transaction identifiers, payment status, amount and currency.



Both business processes share persistent inventory data, connecting product management with customer ordering.



\## 4. Testing Results



| Test scenario | Result |

|---|---|

| Valid product submission | Passed |

| Invalid product correction | Passed |

| Expired product rejection | Passed |

| Successful customer order | Passed |

| Invalid order correction | Passed |

| Failed payment handling | Passed |

| Successful payment retry | Passed |

| Multi-vendor settlement | Passed |

| Automatic stock deduction | Passed |

| Failed payment stock protection | Passed |

| Payment API integration | Passed |

| API payment failure and recovery | Passed |



Testing evidence is available in `evidence/sprint-2/`, including evidence collected during the final implementation stage.



\## 5. Legal, Ethical, Social and Professional Considerations



\- \*\*Legal:\*\* Customer information must be processed in accordance with UK GDPR and the Data Protection Act 2018.

\- \*\*Ethical:\*\* Transparent pricing and commission calculations support fair treatment of producers.

\- \*\*Social:\*\* The marketplace supports local food producers, community accessibility and reduced food waste through expiry validation.

\- \*\*Professional:\*\* Version control, structured documentation, testing evidence and modular implementation support maintainability and accountability.

\- \*\*Security:\*\* A production implementation would require authentication, access control, encrypted communications and secure payment processing.



\## 6. Known Limitations



\- Payments and producer settlements are simulated.

\- Inventory is stored locally in JSON rather than a production database.

\- Order confirmations are generated but not delivered through an external email service.

\- Concurrent inventory updates require stronger transaction controls.

\- Payment service outages require additional exception handling.

\- Production deployment would require further security and scalability testing.



\## 7. Sprint Outcome



The prototype demonstrates both core business processes, automated business rules, shared inventory data, alternative execution pathways and HTTP service integration.



The completed implementation and testing evidence were uploaded to the main GitHub branch in commit `8f66253`.

