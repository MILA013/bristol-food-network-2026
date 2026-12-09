\# System Execution Guide



\## 1. Prerequisites



\- Docker Desktop

\- Camunda Desktop Modeler

\- Python 3.10

\- Git

\- Visual Studio Code or equivalent editor



\## 2. Install Python Dependencies



From the repository root:



```powershell

pip install -r requirements.txt

```



\## 3. Start Camunda



```powershell

cd camunda-runtime

Copy-Item .env.example .env

docker compose up -d

docker compose ps

cd ..

```



For an existing installation, retain the existing `.env` configuration.



Wait until the orchestration container is healthy.



\## 4. Access Camunda



\- Operate: http://localhost:8080/operate

\- Tasklist: http://localhost:8080/tasklist



\## 5. Deploy Models and Forms



Using Camunda Desktop Modeler, deploy:



\- `forms/product\_submission\_form.form`

\- `forms/customer\_order\_form.form`

\- `forms/payment\_retry\_form.form`

\- `product-inventory-management.bpmn`

\- `order-payment-management.bpmn`



Use the local Camunda REST endpoint.



\## 6. Start the Payment API



Open a separate terminal:



```powershell

python .\\services\\payment\_api.py

```



Health endpoint: http://127.0.0.1:5001/health



\## 7. Execute Product Management



Start a product management process instance and complete the product submission form.



Run the product worker:



```powershell

python .\\workers\\camunda\_worker.py

```



Repeat worker execution when required for subsequent tasks.



Valid products are stored in `inventory.json`.



\## 8. Start the Order Worker



In a separate terminal:



```powershell

python .\\workers\\order\_worker.py

```



Keep the payment API and order worker running. Avoid starting duplicate order workers.



\## 9. Execute Order Management



1\. Start an order management process instance.

2\. Submit customer details and select available products.

3\. Enter valid quantities and a payment method.

4\. Select a simulated payment outcome.

5\. Complete the retry task if payment fails.

6\. Inspect execution and process variables in Operate.

7\. Verify inventory deduction after successful payment.



\## 10. Expected Results



\- Successful order completion.

\- Payment transaction identifier.

\- Automatic 5% commission calculation.

\- Individual producer settlement calculations.

\- Updated inventory quantities.

\- Generated order confirmation.



\## 11. Environment Limitations



The prototype was tested using a local Camunda Docker environment. A fresh installation may require additional runtime configuration or local supporting directories.



Payment transactions and producer settlements are simulated. No real financial transactions are performed.

