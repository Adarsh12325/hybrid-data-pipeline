resource "google_sql_database_instance" "db" {
  name = "pipeline-db"
  database_version = "POSTGRES_13"
  region = var.gcp_region
  settings { tier = "db-f1-micro" }
}
