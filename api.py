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

