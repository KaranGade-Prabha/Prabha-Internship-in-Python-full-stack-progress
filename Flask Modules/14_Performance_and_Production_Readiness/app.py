from flask import Flask,jsonify
from time import perf_counter
app=Flask(__name__)

@app.route("/health")
def health(): return jsonify(status="healthy")

@app.route("/api/performance-demo")
def performance():
    start=perf_counter(); total=sum(range(100000))
    elapsed=(perf_counter()-start)*1000
    response=jsonify(result=total,elapsed_ms=round(elapsed,3))
    response.headers["Cache-Control"]="no-store"
    return response

if __name__=="__main__": app.run(debug=True)
