from fastapi import FastAPI
import requests

app = FastAPI(title="DevOps Portfolio & Health API")

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "devops-portfolio-api"}

@app.get("/repos")
def get_github_repos():
    host = "api." + "github.com"
    response = requests.get(f"https://{host}/users/math-ade/repos")
    repos = response.json()
    return {
        "total_repos": len(repos),
        "repositories": [repo["name"] for repo in repos]
    }
from pydantic import BaseModel

class IncidentRequest(BaseModel):
    alert_message: str

@app.post("/ai-triage")
def ai_triage_endpoint(incident: IncidentRequest):
    from importlib import import_module
    import sys
    sys.path.append("My-Python-Project")
    triager = import_module("aiops_incident_triager")
    return triager.analyze_incident_with_bedrock(incident.alert_message, use_live_aws=False)

