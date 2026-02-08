# ADR 001: Internal Minikube Docker Build

## Status
Accepted

## Date
2026-02-09

## Context
Deploying to local Kubernetes (Minikube) often involves a bottleneck in getting Docker images from the host machine into the cluster. Standard workflows (pushing to a registry or using `minikube image load`) can be slow due to image size and transfer overhead, especially for large frontend/backend images.

## Decision
We decided to use Minikube's built-in Docker daemon for builds. By configuring the host shell environment with `minikube -p minikube docker-env`, the local `docker build` command sends instructions directly to the daemon running *inside* the Minikube node.

## Consequences
### Positive
- **Speed**: No need to transfer image layers between host and cluster.
- **Simplicity**: No need for a local Docker registry (e.g., Docker Hub or localhost:5000).
- **Consistency**: The image is immediately available to Kubernetes for deployment.

### Negative
- **Environment Dependency**: Requires the shell to be correctly configured with `docker-env` before building.
- **Resource Usage**: Building images consumes CPU/RAM within the Minikube VM.
