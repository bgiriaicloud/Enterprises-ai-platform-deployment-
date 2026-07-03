variable "azure_location" {
  type        = string
  description = "Target Azure region location."
  default     = "East US"
}

variable "project_name" {
  type        = string
  description = "Identified project prefix."
  default     = "enterpriseai"
}

variable "environment" {
  type        = string
  description = "Execution environment name."
  default     = "production"
}
