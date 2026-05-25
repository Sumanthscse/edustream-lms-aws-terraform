@echo off
REM Replace API_URL with terraform output api_url
set API_URL=https://your-api-id.execute-api.ap-south-1.amazonaws.com
curl %API_URL%/health
curl -X POST %API_URL%/courses -H "Content-Type: application/json" -d "{\"title\":\"AWS Cloud Basics\",\"category\":\"Cloud\",\"level\":\"Beginner\"}"
curl %API_URL%/courses
