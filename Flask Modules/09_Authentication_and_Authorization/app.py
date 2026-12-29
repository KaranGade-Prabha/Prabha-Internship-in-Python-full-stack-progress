from flask import Flask, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
app=Flask(__name__)
app.secret_key=os.getenv("FLASK_SECRET_KEY","local-only-change-this")
users={"student":{"password_hash":generate_password_hash("Practice123!"),"role":"student"}}

def login_required(fn):
    @wraps(fn)
    def wrapper(*args,**kwargs):
        if "username" not in session: return jsonify(error="Login required"),401
        return fn(*args,**kwargs)
    return wrapper

@app.route("/register",methods=["POST"])
def register():
    data=request.get_json(silent=True) or {}
    name,pw=data.get("username"),data.get("password")
    if not isinstance(name,str) or not isinstance(pw,str) or len(pw)<8:
        return jsonify(error="Username and password (8+ chars) required"),400
    if name in users: return jsonify(error="User exists"),409
    users[name]={"password_hash":generate_password_hash(pw),"role":"student"}
    return jsonify(message="Registered"),201

@app.route("/login",methods=["POST"])
def login():
    data=request.get_json(silent=True) or {}; user=users.get(data.get("username"))
    if not user or not check_password_hash(user["password_hash"],data.get("password","")):
        return jsonify(error="Invalid credentials"),401
    session["username"]=data["username"]
    return jsonify(message="Logged in")

@app.route("/me")
@login_required
def me():
    name=session["username"]; return jsonify(username=name,role=users[name]["role"])

@app.route("/logout",methods=["POST"])
def logout():
    session.clear(); return jsonify(message="Logged out")

if __name__=="__main__": app.run(debug=True)
