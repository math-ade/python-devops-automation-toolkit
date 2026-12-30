# Python DevOps & Automation Toolkit

A practical suite of Python utilities for GitHub repository automation, AWS infrastructure auditing, REST API microservices, and spreadsheet reporting.

## Key Modules
- **`My-Python-Project/github_commander.py`**: Interactive CLI tool powered by the GitHub REST API (`requests`) and `subprocess` to audit all repositories for missing metadata, clone/sync every repository locally, create/push new repositories, and bulk-update repository topic tags.
- **`api.py`**: Lightweight REST microservice built with **FastAPI** and **Uvicorn** providing `/health` and `/repos` endpoints with interactive Swagger documentation.
- **`My-Python-Project/main.py`**: Automated AWS EC2 instance auditor (`boto3` + `moto` local cloud simulation) and GitHub repository portfolio exporter (`openpyxl`).

## Quick Start
```bash
pip install requests openpyxl boto3 moto fastapi uvicorn
python My-Python-Project/github_commander.py
uvicorn api:app --reload
```
