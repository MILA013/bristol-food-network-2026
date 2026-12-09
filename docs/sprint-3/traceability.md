\# Model and Implementation Traceability



\## Functional Traceability



The following table connects business objectives with operational processes and their technical implementation.



| Business objective | Operational process | Implementation |

|---|---|---|

| Improve producer market access | Product submission | Product submission form |

| Maintain accurate inventory | Product validation and inventory update | validate\_product.py and update\_inventory.py |

| Reduce food waste | Expiry date validation | Product validation worker |

| Enable customer purchasing | Customer order submission | Customer order form |

| Support multiple producers | Multi-vendor order management | order\_worker.py |

| Enable payment processing | Process payment | payment\_api.py |

| Recover unsuccessful payments | Retry payment | Payment retry form |

| Ensure transparent commission | Calculate commission | 5% commission calculation |

| Support producer payments | Settle producer payments | Producer settlement logic |

| Maintain stock accuracy | Inventory deduction | Automatic stock deduction |

| Inform customers | Order confirmation | Confirmation generation |



\## Model Relationships



The i\* Strategic Dependency and Strategic Rationale models represent stakeholder relationships, objectives and organisational requirements.



The strategic BPMN model provides the overall business process context.



The two operational BPMN models implement the selected functionalities through user tasks, service tasks, gateways and process variables.



\## Verification



Execution evidence is available in the evidence/sprint-2 directory.



Detailed element-level consistency between the strategic and i\* models and the final operational implementation remains subject to final model review.

