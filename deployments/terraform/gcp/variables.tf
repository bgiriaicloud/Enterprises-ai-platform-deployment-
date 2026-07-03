variable "gcp_project_id" {
  type        = string
  description = "Target Google Cloud Project Identifier."
  default     = "enterprise-ai-gcp-project"
}

variable "gcp_region" {
  type        = string
  description = "Target deployment GCP region."
  default     = "us-central1"
}

variable "project_name" {
  type        = string
  description = "Identified project prefix."
  default     = "enterprise-ai"
}

variable "environment" {
  type        = string
  description = "Execution environment name."
  default     = "production"
}
