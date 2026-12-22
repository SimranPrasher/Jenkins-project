pipeline {
    agent any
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
        stage('Deploy') {
            steps {
                sh 'docker rm -f myapp || true'
                sh 'docker run -d --name myapp -p 127.0.0.1:5050:8000 myapp:$BUILD_NUMBER'
            }
        }
    }
}
