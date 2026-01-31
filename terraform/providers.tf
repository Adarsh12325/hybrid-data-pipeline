provider "aws" {
  region = "us-east-1"
  access_key = "test"
  secret_key = "test"
  endpoints {
    s3 = "http://localhost:4566"
    sqs = "http://localhost:4566"
    dynamodb = "http://localhost:4566"
    iam = "http://localhost:4566"
  }
}

provider "google" {
  project = var.gcp_project_id
  region  = var.gcp_region
  credentials = file(var.gcp_keyfile_path)
}
