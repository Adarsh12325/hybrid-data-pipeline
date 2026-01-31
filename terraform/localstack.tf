resource "aws_s3_bucket" "bucket" {
  bucket = "hybrid-cloud-bucket"
}

resource "aws_sqs_queue" "queue" {
  name = "data-processing-queue"
}

resource "aws_dynamodb_table" "table" {
  name = "processed-records"
  hash_key = "recordid"
  billing_mode = "PAY_PER_REQUEST"

  attribute {
    name = "recordid"
    type = "S"
  }
}
