import os
from flask import Flask, request, jsonify
import mysql.connector
from mysql.connector import Error
app = Flask(__name__)

def connect_db():
    return mysql.connector.connect(host=os.getenv("DB_HOST","localhost"),
        user=os.getenv("DB_USER","root"), password=os.getenv("DB_PASSWORD",""),
        database=os.getenv("DB_NAME","flask_practice"))

@app.route("/api/students", methods=["GET"])
def students():
    conn=cur=None
    try:
        conn=connect_db(); cur=conn.cursor(dictionary=True)
        cur.execute("SELECT id,name,course FROM students ORDER BY id")
        return jsonify(data=cur.fetchall())
    except Error:
        app.logger.exception("Database query failed")
        return jsonify(error="Database operation failed"),500
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

@app.route("/api/students", methods=["POST"])
def add_student():
    data=request.get_json(silent=True) or {}
    name,course=data.get("name"),data.get("course")
    if not isinstance(name,str) or not name.strip() or not isinstance(course,str) or not course.strip():
        return jsonify(error="name and course are required"),400
    conn=cur=None
    try:
        conn=connect_db(); cur=conn.cursor()
        cur.execute("INSERT INTO students(name,course) VALUES(%s,%s)",(name,course))
        conn.commit()
        return jsonify(id=cur.lastrowid,name=name,course=course),201
    except Error:
        if conn: conn.rollback()
        app.logger.exception("Insert failed")
        return jsonify(error="Could not save student"),500
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

if __name__ == "__main__":
    app.run(debug=True)
