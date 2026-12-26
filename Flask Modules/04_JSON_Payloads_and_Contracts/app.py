from flask import Flask, request, jsonify
from datetime import datetime
from decimal import Decimal
from uuid import uuid4


app = Flask(__name__)


# Temporary database
students = {}



# 1. RESPONSE CONTRACT


def success_response(message, data=None, metadata=None, status=200):

    response = {
        "success": True,
        "message": message,
        "data": data,
        "metadata": metadata or {}
    }

    return jsonify(response), status


def error_response(message, errors=None, status=400):

    response = {
        "success": False,
        "message": message,
        "data": None,
        "errors": errors or {}
    }

    return jsonify(response), status



# 2. SERIALIZATION


def serialize_student(student):

    return {
        "id": str(student["id"]),
        "name": student["name"],
        "email": student["email"],
        "age": student["age"],
        "fees": str(student["fees"]),
        "address": student["address"],
        "created_at": student["created_at"].isoformat()
    }



# 3. CONTENT NEGOTIATION


def check_json_response():

    if request.headers.get("Accept"):

        if request.accept_mimetypes.best_match(
            ["application/json"]
        ) is None:

            return False

    return True



# 4. HOME ROUTE


@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Student Management API",
        "version": "1.0",
        "status": "running"
    })



# 5. CREATE STUDENT


@app.route("/api/students", methods=["POST"])
def create_student():

    if not request.is_json:

        return error_response(
            "Content-Type must be application/json",
            status=415
        )

    if not check_json_response():

        return error_response(
            "Only JSON responses are supported",
            status=406
        )

    data = request.get_json(silent=True)

    if not isinstance(data, dict):

        return error_response(
            "Invalid JSON object",
            status=400
        )

    errors = {}

    # Required fields
    required_fields = ["name", "email", "age"]

    for field in required_fields:

        if field not in data:

            errors[field] = "This field is required"

    # Type validation
    if "name" in data and (
        not isinstance(data["name"], str)
        or not data["name"].strip()
    ):

        errors["name"] = "Name must be a non-empty string"

    if "email" in data and (
        not isinstance(data["email"], str)
        or "@" not in data["email"]
    ):

        errors["email"] = "Enter a valid email"

    if "age" in data and (
        type(data["age"]) is not int
        or data["age"] <= 0
    ):

        errors["age"] = "Age must be a positive integer"

    # Nested field validation
    address = data.get("address", {})

    if not isinstance(address, dict):

        errors["address"] = "Address must be an object"

    else:

        for field in ["city", "state"]:

            if field in address and not isinstance(
                address[field], str
            ):

                errors[f"address.{field}"] = (
                    f"{field} must be a string"
                )

    if errors:

        return error_response(
            "Validation failed",
            errors,
            400
        )

    # Create student
    student = {
        "id": uuid4(),
        "name": data["name"].strip(),
        "email": data["email"],
        "age": data["age"],
        "fees": Decimal("25000.50"),
        "address": address,
        "created_at": datetime.now()
    }

    students[str(student["id"])] = student

    return success_response(
        "Student created successfully",
        serialize_student(student),
        {"count": 1},
        201
    )



# 6. GET ALL STUDENTS


@app.route("/api/students", methods=["GET"])
def get_students():

    if not check_json_response():

        return error_response(
            "Only JSON responses are supported",
            status=406
        )

    student_list = [
        serialize_student(student)
        for student in students.values()
    ]

    return success_response(
        "Students retrieved successfully",
        student_list,
        {"count": len(student_list)}
    )



# 7. GET SINGLE STUDENT


@app.route("/api/students/<student_id>", methods=["GET"])
def get_student(student_id):

    student = students.get(student_id)

    if not student:

        return error_response(
            "Student not found",
            {"student_id": "Invalid student ID"},
            404
        )

    return success_response(
        "Student retrieved successfully",
        serialize_student(student),
        {"count": 1}
    )



# 8. HEALTH CHECK


@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })



# 9. SERVER


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )