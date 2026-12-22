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
