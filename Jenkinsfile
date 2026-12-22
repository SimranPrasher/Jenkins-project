pipeline {
    agent any
    environment {
        PATH = "/usr/local/bin:/opt/homebrew/bin:${env.HOME}/.docker/bin:${env.PATH}"
    }
    stages {
        stage('Check Docker') {
            steps {
                sh 'docker version'
            }
        }
    }
}
