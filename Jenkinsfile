// Jenkinsfile
pipeline {
    agent any
    
    environment {
        PROJECT_NAME = "fraud-detection-mlops"
        IMAGE_NAME   = "fraud-detection-api"
        STUDENT_NAME = "Anas Saleem"
        SAP_ID       = "70150802"
    }

    stages {
        stage('System Check') {
            steps {
                echo "Starting CI/CD Pipeline for ${STUDENT_NAME} (SAP ID: ${SAP_ID})"
                sh 'python3 --version'
                sh 'docker --version'
                sh 'kubectl version --client'
            }
        }

        stage('Code Lint & Test Setup') {
            steps {
                echo "Validating Python Application Code Structure..."
                sh 'test -f app/main.py'
                sh 'test -f requirements.txt'
            }
        }

        stage('Docker Build') {
            steps {
                echo "Building Docker Image: ${IMAGE_NAME}:latest"
                sh "docker build -t ${IMAGE_NAME}:latest ."
                sh "docker tag ${IMAGE_NAME}:latest ${IMAGE_NAME}:v1.0"
            }
        }

        stage('Infrastructure Verification') {
            steps {
                echo "Validating Infrastructure as Code Configurations..."
                dir('terraform') {
                    sh 'terraform version'
                    // Simply checks syntax without modifying active environments
                    sh 'terraform validate'
                }
            }
        }

        stage('Kubernetes Deploy & Rollout') {
            steps {
                echo "Deploying application to local Minikube cluster via manifests..."
                sh "kubectl apply -f kubernetes/deployment.yaml"
                sh "kubectl apply -f kubernetes/service.yaml"
                sh "kubectl rollout status deployment/${PROJECT_NAME} --timeout=60s"
            }
        }
    }

    post {
        success {
            echo "Pipeline completed successfully! Real-time Fraud Detection app is live and stable."
        }
        failure {
            echo "Pipeline failed. Please inspect the build logs to troubleshoot."
        }
    }
}