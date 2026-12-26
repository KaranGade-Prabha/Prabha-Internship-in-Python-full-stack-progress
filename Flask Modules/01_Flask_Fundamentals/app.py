from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Flask!"

@app.route("/api/hello")
def hello():
    return jsonify(message="Hello from Flask", status="success")

if __name__ == "__main__":
    app.run(debug=True)  # Local development only
