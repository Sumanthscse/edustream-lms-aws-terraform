output "courses_table_name" { value = aws_dynamodb_table.courses.name }
output "users_table_name" { value = aws_dynamodb_table.users.name }
output "enrollments_table_name" { value = aws_dynamodb_table.enrollments.name }
