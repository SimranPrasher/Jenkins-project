pipeline {
    agent any
    environment {
        KUBECONFIG = '/var/jenkins_home/kubeconfig'
    }
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t myapp:$BUILD_NUMBER .'
            }
        }
        stage('Test') {
            steps {
                sh 'docker run --rm myapp:$BUILD_NUMBER python -m unittest'
            }
        }
        stage('Deploy to Docker') {
            steps {
                sh 'docker rm -f myapp || true'
                sh 'docker run -d --name myapp -p 127.0.0.1:5050:8000 myapp:$BUILD_NUMBER'
            }
        }
        stage('Deploy to Kubernetes') {
            steps {
                sh 'docker save myapp:$BUILD_NUMBER | docker exec -i devops-control-plane ctr -n k8s.io images import -'
                sh 'sed "s|image: myapp:k8s|image: myapp:$BUILD_NUMBER|" k8s/deployment.yaml | kubectl apply -f -'
                sh 'kubectl rollout status deployment/myapp --timeout=90s || { kubectl rollout undo deployment/myapp; exit 1; }'
            }
        }
    }
}
