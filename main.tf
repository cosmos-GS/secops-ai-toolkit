provider "aws" {
  region                      = "eu-west-1"
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true
  s3_use_path_style           = true

  endpoints {
    s3 = "http://localhost:5000"
  }
}

resource "aws_s3_bucket" "coffre_donnees" {
  bucket = "coffre-secops-terraform"
}

resource "aws_s3_bucket_public_access_block" "blocage_public" {
  bucket                  = aws_s3_bucket.coffre_donnees.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
