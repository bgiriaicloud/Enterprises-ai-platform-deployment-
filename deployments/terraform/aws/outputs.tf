output "vpc_id" {
  value       = module.vpc.vpc_id
  description = "Created VPC Identifier."
}

output "eks_cluster_endpoint" {
  value       = module.eks.cluster_endpoint
  description = "EKS API Cluster Endpoint server address."
}

output "db_endpoint" {
  value       = module.db.db_instance_endpoint
  description = "PostgreSQL RDS connection endpoint URI."
}

output "s3_bucket_name" {
  value       = aws_s3_bucket.artifacts.id
  description = "Enterprise S3 artifact bucket name."
}
