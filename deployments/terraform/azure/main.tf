# Terraform main deployment configuration for Microsoft Azure
provider "azurerm" {
  features {}
}

# 1. Resource Group
resource "azurerm_resource_group" "rg" {
  name     = "${var.project_name}-resources-rg"
  location = var.azure_location
}

# 2. Network Infrastructure (VNet & Subnets)
resource "azurerm_virtual_network" "vnet" {
  name                = "${var.project_name}-vnet"
  address_space       = ["10.0.0.0/16"]
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
}

resource "azurerm_subnet" "aks_subnet" {
  name                 = "aks-subnet"
  resource_group_name  = azurerm_resource_group.rg.name
  virtual_network_name = azurerm_virtual_network.vnet.name
  address_prefixes     = ["10.0.1.0/22"]
}

resource "azurerm_subnet" "db_subnet" {
  name                 = "db-subnet"
  resource_group_name  = azurerm_resource_group.rg.name
  virtual_network_name = azurerm_virtual_network.vnet.name
  address_prefixes     = ["10.0.8.0/24"]
  
  # Delegating subnet to PostgreSQL Flexible Server
  delegation {
    name = "fs"
    service_delegation {
      name    = "Microsoft.DBforPostgreSQL/flexibleServers"
      actions = ["Microsoft.Network/virtualNetworks/subnets/join/action"]
    }
  }
}

# 3. Kubernetes Cluster (AKS)
resource "azurerm_kubernetes_cluster" "aks" {
  name                = "${var.project_name}-aks"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  dns_prefix          = "${var.project_name}-dns"

  default_node_pool {
    name       = "general"
    node_count = 3
    vm_size    = "Standard_D4ds_v5" # 4 vCPUs, 16GB RAM
    vnet_subnet_id = azurerm_subnet.aks_subnet.id
  }

  identity {
    type = "SystemAssigned"
  }

  tags = {
    Environment = var.environment
    Project     = var.project_name
  }
}

# 4. Persistent Database (Azure Database for PostgreSQL Flexible Server)
resource "azurerm_postgresql_flexible_server" "postgres" {
  name                   = "${var.project_name}-postgres-flex"
  resource_group_name    = azurerm_resource_group.rg.name
  location               = azurerm_resource_group.rg.location
  version                = "16"
  delegated_subnet_id    = azurerm_subnet.db_subnet.id
  
  administrator_login    = "prod_app_user"
  administrator_password = "azure_super_secure_vault_secret_change_me_123!"

  storage_mb = 131072 # 128 GB
  sku_name   = "GP_Standard_D4ds_v5" # General Purpose v5 SKU

  backup_retention_days        = 30
  geo_redundant_backup_enabled = false
  auto_grow_enabled            = true

  depends_on = [azurerm_subnet.db_subnet]
}

# 5. In-Memory Cache (Azure Cache for Redis)
resource "azurerm_redis_cache" "redis" {
  name                = "${var.project_name}-redis-prod"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  capacity            = 2
  family              = "P" # Premium SKU supporting VNet clustering
  sku_name            = "Premium"
  enable_non_ssl_port = false
  minimum_tls_version = "1.2"

  redis_configuration {
    maxmemory_reserved = 512
    maxmemory_delta    = 512
    maxmemory_policy   = "allkeys-lru"
  }
}

# 6. Object Storage (Azure Storage Account and Container)
resource "azurerm_storage_account" "storage" {
  name                     = "enterpriseaistorage" # Must be unique across Azure globally
  resource_group_name      = azurerm_resource_group.rg.name
  location                 = azurerm_resource_group.rg.location
  account_tier             = "Standard"
  account_replication_type = "GRS" # Geo-Redundant storage for disaster recovery

  blob_properties {
    versioning_enabled = true
  }

  tags = {
    Environment = var.environment
    Project     = var.project_name
  }
}

resource "azurerm_storage_container" "container" {
  name                  = "enterprise-ai-artifacts"
  storage_account_name  = azurerm_storage_account.storage.name
  container_access_type = "private"
}
