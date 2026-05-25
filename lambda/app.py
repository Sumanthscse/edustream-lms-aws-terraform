import json
import os
import time
import uuid
import boto3
from decimal import Decimal

dynamodb = boto3.resource("dynamodb")
COURSES_TABLE = os.environ["COURSES_TABLE"]
USERS_TABLE = os.environ["USERS_TABLE"]
ENROLLMENTS_TABLE = os.environ["ENROLLMENTS_TABLE"]

courses = dynamodb.Table(COURSES_TABLE)
users = dynamodb.Table(USERS_TABLE)
enrollments = dynamodb.Table(ENROLLMENTS_TABLE)


def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "content-type",
            "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
        },
        "body": json.dumps(body, default=str),
    }


def body_json(event):
    raw = event.get("body") or "{}"
    return json.loads(raw) if isinstance(raw, str) else raw


def lambda_handler(event, context):
    method = event.get("requestContext", {}).get("http", {}).get("method", "GET")
    path = event.get("rawPath", "/")

    if method == "OPTIONS":
        return response(200, {"ok": True})

    if path == "/health":
        return response(200, {"status": "healthy", "service": "EduStream LMS API"})

    if path == "/users" and method == "POST":
        data = body_json(event)
        item = {
            "email": data.get("email"),
            "name": data.get("name", "Unknown"),
            "role": data.get("role", "student"),
            "createdAt": int(time.time()),
        }
        if not item["email"]:
            return response(400, {"error": "email is required"})
        users.put_item(Item=item)
        return response(201, item)

    if path == "/courses" and method == "GET":
        return response(200, {"items": courses.scan().get("Items", [])})

    if path == "/courses" and method == "POST":
        data = body_json(event)
        item = {
            "courseId": data.get("courseId", str(uuid.uuid4())),
            "title": data.get("title", "Untitled Course"),
            "category": data.get("category", "General"),
            "level": data.get("level", "Beginner"),
            "createdAt": int(time.time()),
        }
        courses.put_item(Item=item)
        return response(201, item)

    if path == "/enrollments" and method == "POST":
        data = body_json(event)
        item = {
            "enrollmentId": str(uuid.uuid4()),
            "email": data.get("email"),
            "courseId": data.get("courseId"),
            "progress": Decimal(str(data.get("progress", 0))),
            "createdAt": int(time.time()),
        }
        if not item["email"] or not item["courseId"]:
            return response(400, {"error": "email and courseId are required"})
        enrollments.put_item(Item=item)
        return response(201, item)

    return response(404, {"error": "route not found", "path": path})
