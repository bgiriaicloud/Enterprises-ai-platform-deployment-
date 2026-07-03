output "vpc_name" {
  value       = google_compute_network.vpc.name
  description = "Created VPC Network name."
}

output "gke_cluster_endpoint" {
  value       = google_container_cluster.gke.endpoint
  description = "GKE API Cluster endpoint server address."
}

output "db_connection_name" {
  value       = google_sql_database_instance.postgres.connection_name
  description = "Cloud SQL postgres service connection name string."
}

output "gcs_bucket_name" {
  value       = google_storage_bucket.artifacts.name
  description = "Enterprise GCS artifact bucket name."
}
