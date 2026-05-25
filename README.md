# EduStream LMS Deployment on AWS using Terraform

EduStream is a cloud-deployed Learning Management System project built with a professional single-page `index.html` frontend and automated AWS infrastructure provisioning using Terraform. The project demonstrates how a frontend web application can be packaged with backend serverless services and deployed as Infrastructure as Code.

## Project Overview

This project includes two major parts:

1. **Frontend Build**  
   A responsive LMS-style `index.html` dashboard for courses, learning progress, users, and student interaction.

2. **Terraform Deployment**  
   AWS infrastructure is provisioned automatically using Terraform modules for frontend hosting, backend API, and database storage.

## Architecture

```text
User Browser
   |
   v
CloudFront CDN
   |
   v
Private S3 Bucket
   |
   v
EduStream index.html Frontend
   |
   v
API Gateway HTTP API
   |
   v
AWS Lambda Backend
   |
   v
DynamoDB Tables
```

## AWS Services Used

- Amazon S3 for private frontend storage
- Amazon CloudFront for HTTPS content delivery
- Origin Access Control for secure S3 access
- Amazon API Gateway HTTP API for backend endpoints
- AWS Lambda for serverless backend logic
- Amazon DynamoDB for courses, users, and enrollments
- IAM roles and policies for secure service access
- Terraform for Infrastructure as Code automation

## Folder Structure

```text
edustream-terraform-project/
├── frontend/
│   └── index.html
├── lambda/
│   └── app.py
├── modules/
│   ├── api/
│   ├── database/
│   └── frontend/
├── scripts/
│   ├── deploy.cmd
│   └── test-api.cmd
├── main.tf
├── provider.tf
├── variables.tf
├── outputs.tf
├── .gitignore
└── README.md
```

## Deployment Steps

### 1. Configure AWS CLI

```cmd
aws configure
```

Set your AWS Access Key, Secret Key, default region, and output format.

Recommended region:

```text
ap-south-1
```

### 2. Initialize Terraform

```cmd
terraform init
```

### 3. Format and Validate Code

```cmd
terraform fmt -recursive
terraform validate
```

### 4. Preview Infrastructure Plan

```cmd
terraform plan
```

### 5. Deploy Infrastructure

```cmd
terraform apply
```

Type `yes` when Terraform asks for confirmation.

## Outputs

After successful deployment, Terraform displays:

- `website_url` — CloudFront URL for the EduStream frontend
- `api_url` — API Gateway endpoint for backend testing
- `s3_bucket_name` — S3 bucket used for frontend hosting

## API Testing

Copy the `api_url` from Terraform output and test:

```cmd
curl <api_url>/health
```

Add a sample course:

```cmd
curl -X POST <api_url>/courses -H "Content-Type: application/json" -d "{\"title\":\"AWS Cloud Basics\",\"category\":\"Cloud\",\"level\":\"Beginner\"}"
```

List courses:

```cmd
curl <api_url>/courses
```

## Destroy Resources

To remove all AWS resources created by Terraform:

```cmd
terraform destroy
```

Type `yes` to confirm.

## Project Highlights

- Built a professional EduStream LMS frontend using a single `index.html` file
- Automated AWS deployment using Terraform modules
- Implemented serverless backend using Lambda and API Gateway
- Used DynamoDB tables for application data storage
- Secured frontend hosting using private S3 and CloudFront OAC
- Designed project structure suitable for resume, GitHub, and internship demonstration

## Author

**Sumanth S**  
Cloud / DevOps / AWS / Terraform Project
