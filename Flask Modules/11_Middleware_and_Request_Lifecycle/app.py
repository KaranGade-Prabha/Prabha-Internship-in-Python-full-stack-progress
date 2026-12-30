from flask import Flask, request, jsonify, g
from werkzeug.utils import secure_filename
from pathlib import Path

app = Flask(__name__)

# Before request
@app.before_request
def before():
    g.started = True
    print("Request:", request.method, request.path)

# After request
@app.after_request
def after(response):
    response.headers["X-Practice-App"] = "Flask-Training"
    return response

# Status API
@app.route("/api/status")
def status():
    return jsonify({"request_started": g.started})

# File upload API
@app.route("/api/upload", methods=["POST"])
def upload():

    if "file" not in request.files:
        return jsonify({"error": "File missing"}), 400

    file = request.files["file"]

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    folder = Path("uploads")
    folder.mkdir(exist_ok=True)

    file.save(folder / filename)

    return jsonify({"filename": filename}), 201


if __name__ == "__main__":
    app.run(debug=True)
