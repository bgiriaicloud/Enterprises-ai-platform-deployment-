variable "aws_region" {
  type        = string
  description = "Target deployment AWS region."
  default     = "us-east-1"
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
