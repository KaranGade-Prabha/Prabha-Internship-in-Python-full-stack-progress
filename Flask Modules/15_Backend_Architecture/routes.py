from flask import Blueprint,request,jsonify
from services import create_student,list_students
students_bp=Blueprint("students",__name__)
@students_bp.route("/students",methods=["GET"])
def get_students(): return jsonify(data=list_students())
@students_bp.route("/students",methods=["POST"])
def post_student():
    data=request.get_json(silent=True) or {}
    if not isinstance(data.get("name"),str) or not data["name"].strip():
        return jsonify(error="name is required"),400
    return jsonify(data=create_student(data["name"].strip())),201
