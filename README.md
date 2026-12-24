# Jenkins-project
# Jenkins CI/CD Pipeline with Docker

A push to GitHub is automatically built, tested and deployed as a Docker container.

**Flow:** GitHub → Jenkins (Poll SCM) → Docker build → unit test → deploy

## Tools
Jenkins, Docker, GitHub, Python

## Pipeline
1. **Build:** creates an image tagged with the build number
2. **Test:** runs unit tests inside the image
3. **Deploy:** replaces the running container (port 5050)

## Run it
Create a Jenkins Pipeline job from this repository, with Docker available to Jenkins.
Then open http://localhost:5050.

## Problem I solved
Jenkins failed with "not in a git directory" after the container user changed.
I fixed it by configuring Git's safe.directory setting.

## Screenshots

Successful Jenkins build
![Successful Jenkins build](build.png)

Deployed app, Version 2
![Deployed app showing Version 2](app.png)

## Kubernetes
Runs 3 replicas on a local kind cluster, with a readiness probe.

    kind create cluster --name devops
    docker build -t myapp:k8s .
    kind load docker-image myapp:k8s --name devops
    kubectl apply -f k8s/deployment.yaml
    kubectl port-forward deployment/myapp 5051:8000

Tested: scaling, self-healing, rolling update, rollback and a failing release.


**Flow:** GitHub → Jenkins (Poll SCM) → Docker build → unit test → deploy to Docker and Kubernetes

4. **Deploy to Kubernetes:** loads the image into kind, applies the YAML and rolls back if the rollout fails


Successful build with Kubernetes deployment
![Successful Jenkins build](k8s-build.png)




