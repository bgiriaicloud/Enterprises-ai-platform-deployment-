# Terraform main deployment configuration for GCP
provider "google" {
  project = var.gcp_project_id
  region  = var.gcp_region
}

# 1. Network Infrastructure (VPC & Subnets)
resource "google_compute_network" "vpc" {
  name                    = "${var.project_name}-vpc"
  auto_create_subnetworks = false
}

resource "google_compute_subnetwork" "subnet" {
  name          = "${var.project_name}-subnet"
  ip_cidr_range = "10.0.0.0/20"
  region        = var.gcp_region
  network       = google_compute_network.vpc.id

  secondary_ip_range {
    range_name    = "pods"
    ip_cidr_range = "10.4.0.0/14"
  }

  secondary_ip_range {
    range_name    = "services"
    ip_cidr_range = "10.8.0.0/20"
  }
}

# 2. Kubernetes Cluster (GKE)
resource "google_container_cluster" "gke" {
  name     = "${var.project_name}-gke"
  location = var.gcp_region

  network    = google_compute_network.vpc.name
  subnetwork = google_compute_subnetwork.subnet.name

  # Enable IP Aliasing for Autopilot/Standard pod routing
  ip_allocation_policy {
    cluster_secondary_range_name  = "pods"
    services_secondary_range_name = "services"
  }

  # Production recommended minimum nodes configuration
  initial_node_count = 1
  
  node_config {
    machine_type = "e2-standard-4"
    oauth_scopes = [
      "https://www.googleapis.com/auth/cloud-platform"
    ]
    labels = {
      environment = var.environment
    }
  }

  lifecycle {
    ignore_changes = [node_config[0].oauth_scopes]
  }
}

# 3. Persistent Database (Cloud SQL PostgreSQL)
resource "google_sql_database_instance" "postgres" {
  name             = "${var.project_name}-postgres-db"
  database_version = "POSTGRES_16"
  region           = var.gcp_region

  settings {
    tier = "db-custom-4-16384" # 4 vCPUs, 16GB RAM

    ip_configuration {
      ipv4_enabled    = true
      private_network = null # For public/authorized network simplicity
    }

    backup_configuration {
      enabled    = true
      start_time = "02:00"
    }

    location_preference {
      zone = "${var.gcp_region}-a"
    }
  }
}

resource "google_sql_user" "db_user" {
  name     = "prod_app_user"
  instance = google_sql_database_instance.postgres.name
  password = "gcp_super_secure_vault_secret_change_me"
}

# 4. In-Memory Cache (Memorystore Redis)
resource "google_redis_instance" "redis" {
  name           = "${var.project_name}-redis-cache"
  tier           = "STANDARD_HA"
  memory_size_gb = 5
  region         = var.gcp_region

  authorized_network = google_compute_network.vpc.id

  redis_version = "REDIS_7_0"
  display_name  = "Enterprise AI Platform Redis Cache"
}

# 5. Object Storage (Cloud Storage Bucket for Artifacts)
resource "google_storage_bucket" "artifacts" {
  name          = "${var.project_name}-artifacts-production"
  location      = var.gcp_region
  force_destroy = false

  uniform_bucket_level_access = true

  versioning {
    enabled = true
  }

  encryption {
    default_kms_key_name = null # Let Google manage standard CMEK keys
  }
}
