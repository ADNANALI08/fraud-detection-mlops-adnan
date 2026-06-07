terraform {
  required_providers {
    local = { source = "hashicorp/local", version = "~> 2.4" }
    null  = { source = "hashicorp/null",  version = "~> 3.2" }
  }
}
provider "local" {}
provider "null" {}

variable "project_name" { default = "fraud-detection-mlops" }
variable "student_name" { default = "Adnan Ali" }
variable "sap_id"       { default = "70148007" }
variable "replicas"     { default = 2 }
variable "app_port"     { default = 8000 }

resource "local_file" "k8s_deployment" {
  filename = "../k8s/deployment.yaml"
  content  = <<-EOT
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fraud-detection-mlops
  labels:
    app: fraud-detection
    student: Adnan-Ali
    sap_id: "70148007"
spec:
  replicas: 2
  selector:
    matchLabels:
      app: fraud-detection
  template:
    metadata:
      labels:
        app: fraud-detection
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/path: "/metrics"
        prometheus.io/port: "8000"
    spec:
      containers:
      - name: fraud-detection-api
        image: fraud-detection-api:latest
        imagePullPolicy: Never
        ports:
        - containerPort: 8000
        readinessProbe:
          httpGet:
            path: /health/
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 5
        livenessProbe:
          httpGet:
            path: /health/
            port: 8000
          initialDelaySeconds: 15
          periodSeconds: 10
EOT
}

resource "local_file" "k8s_service" {
  filename = "../k8s/service.yaml"
  content  = <<-EOT
apiVersion: v1
kind: Service
metadata:
  name: fraud-detection-mlops-service
spec:
  selector:
    app: fraud-detection
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: NodePort
EOT
}

resource "null_resource" "info" {
  provisioner "local-exec" {
    command = "echo Terraform complete: Adnan Ali SAP 70148007"
  }
}

output "student_info" { value = "Adnan Ali | SAP: 70148007" }
output "replicas"     { value = var.replicas }
output "project"      { value = var.project_name }