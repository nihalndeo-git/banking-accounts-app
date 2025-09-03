# Banking Account Management System with CI/CD Deployment

A minimal Flask REST API for managing bank accounts, plus GitHub Actions CI, Docker, Kubernetes manifests, and a sample Tekton pipeline.

## Quick Start

```bash
# 1) Create and activate a virtual env (optional but recommended)
python -m venv .venv && source .venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run the API
python app.py  # serves on http://localhost:8080
```

### Example cURL
```bash
# Create
curl -s -X POST http://localhost:8080/accounts -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com","balance":500}' | jq

# List
curl -s http://localhost:8080/accounts | jq

# Read
curl -s http://localhost:8080/accounts/1 | jq

# Update
curl -s -X PUT http://localhost:8080/accounts/1 -H "Content-Type: application/json" -d '{"balance":750}' | jq

# Delete
curl -s -X DELETE http://localhost:8080/accounts/1 | jq
```

## Project Structure
```
.
├── app.py
├── requirements.txt
├── tests/
│   └── test_app.py
├── .github/workflows/ci-build.yaml
├── Dockerfile
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
├── tekton/
│   ├── pipeline.yaml
│   └── pipelinerun.yaml
└── .github/ISSUE_TEMPLATE/
    ├── user-story.yml
    └── bug_report.yml
```
## CI Badge
After you push to GitHub, add this badge to the top of README (replace USER and REPO):
```
![CI](https://github.com/USER/REPO/actions/workflows/ci-build.yaml/badge.svg)
```

## Docker
```bash
docker build -t your-docker-username/banking-accounts-app:latest .
docker run -p 8080:8080 your-docker-username/banking-accounts-app:latest
```

## Kubernetes (minikube example)
```bash
# Replace the image in k8s/deployment.yaml with your image
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get pods,svc
kubectl port-forward svc/accounts-svc 8080:8080
```

## Tekton (very minimal example)
```bash
kubectl apply -f tekton/pipeline.yaml
kubectl apply -f tekton/pipelinerun.yaml
# Get logs
tkn pipelinerun logs simple-run -f > pipelinerun.txt
```
