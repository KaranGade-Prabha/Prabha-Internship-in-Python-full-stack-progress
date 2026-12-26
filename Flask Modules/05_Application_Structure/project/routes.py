from flask import Blueprint, jsonify, current_app, g
api = Blueprint("api", __name__)

@api.before_request
def before_api():
    g.started = True

@api.route("/status")
def status():
    return jsonify(app_name=current_app.name, request_started=g.started)
