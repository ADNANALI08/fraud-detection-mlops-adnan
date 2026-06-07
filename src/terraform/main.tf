terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.26.0"
    }
  }
}

provider "kubernetes" {
  config_path = "~/.kube/config" # Points to local kubeconfig context (e.g., Minikube / EKS)
}

resource "kubernetes_namespace" "fraud_system_ns" {
  metadata {
    name = "fraud-detection-prod"
    labels = {
      environment = "production"
      tier        = "backend"
    }
  }
}