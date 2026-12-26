# Python DevOps & Cloud Automation Toolkit

A modular suite of Python CLI tools, REST microservices, and cloud infrastructure auditors built to eliminate repetitive manual administration across GitHub repositories, AWS environments, and operational reporting.

---

## Architecture & Core Modules

### 1. GitHub Repository Commander (`My-Python-Project/github_commander.py`)
An interactive command-line automation tool that integrates directly with the **GitHub REST API v3** (`requests`) and local Git CLI subprocesses (`subprocess`) to manage an entire multi-repository portfolio from a single interface:
* **Automated Portfolio Auditing:** Scans all public repositories for missing descriptions or unconfigured topic tags and flags hygiene gaps automatically.
* **Bulk Local Synchronization:** Automatically clones new repositories or executes `git pull` across all existing local clones in a single batch run.
* **Zero-Click Repository Provisioning:** Creates remote GitHub repositories via authenticated `POST` requests, initializes local Git tracking, sets the `main` branch, and pushes initial commits end-to-end.
* **Programmatic Metadata & Topic Management:** Updates repository topic tags via authenticated `PUT` requests for consistent portfolio categorization.

### 2. Cloud-Native Health & Portfolio Microservice (`api.py`)
A lightweight RESTful microservice built with **FastAPI** and served via **Uvicorn**, designed using standard containerized microservice and Kubernetes probe patterns:
* **`GET /health`:** Readiness and liveness check endpoint returning structured JSON service telemetry (`200 OK`).
* **`GET /repos`:** Live aggregation endpoint that queries the GitHub REST API and returns repository counts and structured metadata.
* **Interactive OpenAPI / Swagger UI:** Auto-generated API documentation available at `/docs`.

### 3. AWS EC2 Infrastructure Auditor & Portfolio Exporter (`My-Python-Project/main.py`)
* **AWS EC2 State & Cost Hygiene Auditor (`boto3` + `moto`):** Uses `boto3` to provision, manage, and audit EC2 instance states (`running` vs. `stopped` instances to prevent idle EBS volume spend), tested locally against simulated AWS cloud infrastructure via `moto` with zero cloud compute cost.
* **Automated Excel Reporting (`openpyxl`):** Extracts live repository metadata (name, primary language, description, URL) via REST API and generates formatted `.xlsx` inventory reports.

---

## Security & Engineering Practices
* **Runtime Secret Handling:** Personal Access Tokens (`PAT`) are requested dynamically via runtime input rather than hardcoded into source files.
* **Environment Isolation:** Virtual environments (`.venv/`), local spreadsheet artifacts, and bytecode caches are excluded via `.gitignore`.

---

## Prerequisites & Quick Start

### 1. Install Dependencies
```bash
pip install requests openpyxl boto3 moto fastapi uvicorn
```

### 2. Run the GitHub Repository Commander
```bash
python My-Python-Project/github_commander.py
```

### 3. Launch the FastAPI Microservice
```bash
uvicorn api:app --reload
```
Open `http://localhost:8000/docs` in your browser to test the endpoints interactively.

---

## Sample Terminal Output

### 1. GitHub Repository Commander (Portfolio Audit)
```text
$ python My-Python-Project/github_commander.py
1. Audit all repositories
2. Clone / Sync all repositories locally
3. Create & push a brand-new repository
4. Update topics/tags on a repository

Enter 1, 2, 3, or 4: 1

--- Auditing 17 Repositories ---
[OK] -terraform-aws-docker-pipeline
[OK] aegis-env-security
[OK] aegisops-engine
[OK] airgapped-kubernetes-marathon
[OK] ApexGlow
[OK] automated-gitops-pipeline
[OK] automated-ha-cluster
[OK] Cloudnative-Taskmaster
[OK] DemoApp
[OK] devop-labs
[OK] devoplab
[OK] devops-analytics-ui
[OK] ecs-lab
[OK] international-saas-platform
[OK] project-core-aegis
[OK] python-devops-automation-toolkit
[OK] sovereign-banking-delivery-fabric
```

### 2. AWS EC2 Infrastructure Auditor (`boto3` + `moto`)
```text
$ python My-Python-Project/main.py
Exported 17 repositories to github_portfolio.xlsx!
Instance: i-0332451d9f3f27367 | Type: t3.micro | State: running
Instance: i-bbbde083a0dd7e530 | Type: t3.micro | State: stopped
```

### 3. FastAPI Health & Portfolio Microservice
```text
$ curl -s http://localhost:8000/health
{
  "status": "healthy",
  "service": "devops-portfolio-api"
}
```
