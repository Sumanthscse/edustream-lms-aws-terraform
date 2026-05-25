output "website_url" {
  description = "CloudFront URL for the EduStream LMS frontend"
  value       = module.frontend.website_url
}

output "api_url" {
  description = "API Gateway endpoint for backend services"
  value       = module.api.api_endpoint
}

output "s3_bucket_name" {
  value = module.frontend.bucket_name
}
