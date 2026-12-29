from flask import Flask, request, jsonify, g
from werkzeug.utils import secure_filename
from flask_cors import CORS
from pathlib import Path
app=Flask(__name__)
app.config["MAX_CONTENT_LENGTH"]=2*1024*1024
CORS(app,resources={r"/api/*":{"origins":["http://localhost:3000"]}})

@app.before_request
def before():
    g.started=True
    app.logger.info("Request: %s %s",request.method,request.path)

@app.after_request
def after(response):
    response.headers["X-Practice-App"]="Flask-Training"
    return response

@app.teardown_request
def teardown(error=None):
    pass

@app.route("/api/status")
def status(): return jsonify(request_started=getattr(g,"started",False))

@app.route("/api/upload",methods=["POST"])
def upload():
    if "file" not in request.files: return jsonify(error="File field missing"),400
    file=request.files["file"]
    name=secure_filename(file.filename or "")
    if not name: return jsonify(error="Choose a valid filename"),400
    folder=Path("uploads"); folder.mkdir(exist_ok=True)
    file.save(folder/name)
    return jsonify(filename=name),201

if __name__=="__main__": app.run(debug=True)
