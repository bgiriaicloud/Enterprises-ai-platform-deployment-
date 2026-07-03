output "resource_group_name" {
  value       = azurerm_resource_group.rg.name
  description = "Created Azure Resource Group name."
}

output "aks_cluster_endpoint" {
  value       = azurerm_kubernetes_cluster.aks.kube_config[0].host
  description = "AKS API Cluster endpoint server address."
}

output "db_fqdn" {
  value       = azurerm_postgresql_flexible_server.postgres.fqdn
  description = "PostgreSQL Flexible Server fully qualified domain name."
}

output "storage_account_name" {
  value       = azurerm_storage_account.storage.name
  description = "Azure Blob Storage Account name."
}
