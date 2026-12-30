# Python DevOps & Cloud Automation Toolkit
![Python DevOps Toolkit CI](https://github.com/math-ade/python-devops-automation-toolkit/actions/workflows/ci.yml/badge.svg)

A modular suite of Python CLI tools, AIOps incident triagers, REST microservices, and AWS security auditors built to eliminate repetitive manual administration across GitHub repositories, cloud infrastructure, and operational reporting.

---

## Architecture & Core Modules

### 1. Amazon Bedrock AIOps Incident Triager (`My-Python-Project/aiops_incident_triager.py`)
An AI-powered operational triage utility built with **`boto3` (`bedrock-runtime`)** that ingests cloud security or infrastructure alerts and generates structured root-cause diagnostics and exact AWS CLI remediation runbooks (with a zero-cost local simulation mode for CI/CD testing).

### 2. GitHub Repository Commander (`My-Python-Project/github_commander.py`)
An interactive command-line automation tool that integrates directly with the **GitHub REST API v3** (`requests`) and local Git CLI subprocesses (`subprocess`) to manage an entire multi-repository portfolio from a single interface:
* **Automated Portfolio Auditing:** Scans all public repositories for missing descriptions or unconfigured topic tags and flags hygiene gaps automatically.
* **Bulk Local Synchronization:** Automatically clones new repositories or executes `git pull` across all existing local clones in a single batch run.
* **Zero-Click Repository Provisioning:** Creates remote GitHub repositories via authenticated `POST` requests, initializes local Git tracking, sets the `main` branch, and pushes initial commits end-to-end.
* **Programmatic Metadata & Topic Management:** Updates repository topic tags via authenticated `PUT` requests for consistent portfolio categorization.

### 3. Cloud-Native Health, Portfolio & AIOps Microservice (`api.py`)
A lightweight RESTful microservice built with **FastAPI** and served via **Uvicorn**, designed using standard containerized microservice and Kubernetes probe patterns:
* **`GET /health`:** Readiness and liveness check endpoint returning structured JSON service telemetry (`200 OK`).
* **`GET /repos`:** Live aggregation endpoint that queries the GitHub REST API and returns repository counts and structured metadata.
* **`POST /ai-triage`:** Accepts live cloud alert payloads and returns automated root-cause analysis and remediation commands.
* **Interactive OpenAPI / Swagger UI:** Auto-generated API documentation available at `/docs`.

### 4. AWS Cloud Security & Infrastructure Auditors (`My-Python-Project/s3_iam_auditor.py` & `main.py`)
* **AWS S3 & IAM Compliance Auditor (`boto3` + `moto`):** Audits S3 buckets for Public Access Block compliance and inspects IAM users for active MFA devices.
* **AWS EC2 State & Cost Hygiene Auditor (`boto3` + `moto`):** Audits EC2 instance states (`running` vs. `stopped` instances to prevent idle EBS volume spend) against simulated AWS cloud infrastructure with zero cloud compute cost.
* **Automated Excel Reporting (`openpyxl`):** Extracts live repository metadata (name, primary language, description, URL) via REST API and generates formatted `.xlsx` inventory reports.

---

## Security & CI/CD Engineering Practices
* **Automated GitHub Actions CI (`.github/workflows/ci.yml`):** Runs `flake8` syntax checks, executes simulated AWS S3/IAM audits, and verifies FastAPI service loading on every push to `main`.
* **Runtime Secret Handling:** Personal Access Tokens (`PAT`) are requested dynamically via runtime input rather than hardcoded into source files.
* **Environment Isolation:** Virtual environments (`.venv/`), local spreadsheet artifacts, and bytecode caches are excluded via `.gitignore`.

---

## Prerequisites & Quick Start

### 1. Install Dependencies
```bash
pip install requests openpyxl boto3 moto fastapi uvicorn
```

### 2. Run the CLI Tools & Security Auditors
```bash
python My-Python-Project/github_commander.py
python My-Python-Project/s3_iam_auditor.py
python My-Python-Project/aiops_incident_triager.py
```

### 3. Launch the FastAPI Microservice
```bash
uvicorn api:app --reload
```
Open `http://localhost:8000/docs` in your browser to test `/health`, `/repos`, and `/ai-triage` interactively.

---

## Sample Terminal Output

### 1. Amazon Bedrock AIOps Incident Triager
```text
$ python My-Python-Project/aiops_incident_triager.py
{
  "engine": "Amazon Bedrock (Simulated Local Mode)",
  "severity": "HIGH",
  "root_cause": "S3 bucket 'legacy-unprotected-bucket' lacks Public Access Block configuration, exposing objects to potential public ACL/policy reads.",
  "remediation_cli": "aws s3api put-public-access-block --bucket legacy-unprotected-bucket --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true"
}
```

### 2. GitHub Repository Commander (Portfolio Audit)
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

### 3. AWS EC2 Infrastructure Auditor (`boto3` + `moto`)
```text
$ python My-Python-Project/main.py
Exported 17 repositories to github_portfolio.xlsx!
Instance: i-0332451d9f3f27367 | Type: t3.micro | State: running
Instance: i-bbbde083a0dd7e530 | Type: t3.micro | State: stopped
```
