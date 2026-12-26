from flask import Flask, request

app = Flask(__name__)

@app.route("/details")
def details():

    return {
        "method": request.method,
        "path": request.path,
        "url": request.url
    }

if __name__ == "__main__":
    app.run(debug=True)