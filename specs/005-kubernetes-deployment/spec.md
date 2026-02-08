# Spec 005: Local Kubernetes Deployment

## Overview
This specification defines the migration of the Todo Chatbot application from a Vercel-only deployment to a local Kubernetes (Minikube) environment using Helm charts.

## Objectives
1.  **Containerization**: Both frontend and backend must be available as Docker images.
2.  **Orchestration**: Use Helm to manage Kubernetes manifests.
3.  **Local Dev Experience**: Simplify deployment on Minikube.
4.  **Phase 4 Isolation**: Deploy the latest changes to a separate Vercel project to preserve Phase 3.

## Architecture
- **Backend Service**: FastAPI app running in a container, exposed via a K8s ClusterIP service.
- **Frontend Service**: Next.js app running in a container, exposed via a K8s NodePort or LoadBalancer (Minikube tunnel).
- **Configuration**: Uses Kubernetes Secrets for sensitive data (DB URL, Gemini Key) and ConfigMaps for non-sensitive data (API URL).

## Requirements

### Docker Containers
- **Backend Dockerfile**:
    - Base: `python:3.11-slim`
    - Install dependencies from `requirements.txt`.
    - Run with `uvicorn`.
- **Frontend Dockerfile**:
    - Base: `node:20-alpine`
    - Build with `npm run build`.
    - Serve with `npm run start`.

### Helm Chart (`todo-chatbot`)
- **Templates**:
    - `backend-deployment.yaml`
    - `backend-service.yaml`
    - `frontend-deployment.yaml`
    - `frontend-service.yaml`
    - `secrets.yaml`
    - `configmap.yaml`
- **Values**:
    - Configurable image tags and replicas.

## Deployment Workflow
1.  `docker build` images.
2.  `minikube image load` images.
3.  `helm install` the chart.
4.  `minikube service` or `kubectl port-forward` to access.

## Verification
- Successful build and push/load of images.
- All pods running and healthy.
- UI reachable and communicating with Backend.
