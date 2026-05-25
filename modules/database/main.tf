variable "project_name" { type = string }

resource "aws_dynamodb_table" "courses" {
  name         = "${var.project_name}-courses"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "courseId"

  attribute {
    name = "courseId"
    type = "S"
  }
}

resource "aws_dynamodb_table" "users" {
  name         = "${var.project_name}-users"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "email"

  attribute {
    name = "email"
    type = "S"
  }
}

resource "aws_dynamodb_table" "enrollments" {
  name         = "${var.project_name}-enrollments"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "enrollmentId"

  attribute {
    name = "enrollmentId"
    type = "S"
  }
}
