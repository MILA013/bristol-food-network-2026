# Docker and Camunda Setup

## 1. Prerequisites

- Docker Desktop
- Camunda Desktop Modeler
- Python 3.10 or above
- Visual Studio Code
- Git

## 2. Start Camunda Runtime

Open the project terminal and execute:

```powershell
cd camunda-runtime
docker compose up -d
```

Verify the running containers:

```powershell
docker compose ps
```

## 3. Access Camunda

- Operate: http://localhost:8080/operate
- Tasklist: http://localhost:8080/tasklist
- REST API: http://localhost:8080

## 4. Install Python Dependencies

Return to the project root:

```powershell
cd ..
pip install -r requirements.txt
```

## 5. Deploy the Workflow

- Open Camunda Desktop Modeler.
- Open `product-inventory-management.bpmn`.
- Connect to the local Camunda runtime.
- Deploy the product submission form and BPMN process.
- Start a process instance.

## 6. Execute Python Workers

```powershell
python workers/camunda_worker.py
```

Run the command when service tasks require processing.

## 7. Verify Inventory

```powershell
Get-Content inventory.json
```

Successful product submissions are stored in the local JSON inventory file.

## 8. Stop Camunda

```powershell
cd camunda-runtime
docker compose down
```

## 9. Security and Configuration

Environment variables and sensitive credentials are excluded from GitHub through `.gitignore`.

## 10. Current Limitations

The runtime configuration must be obtained and configured separately until a verified Docker configuration is included in the repository. Python workers currently require manual execution.