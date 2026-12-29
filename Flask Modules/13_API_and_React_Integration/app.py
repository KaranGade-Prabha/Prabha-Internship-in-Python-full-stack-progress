from flask import Flask,request,jsonify
from flask_cors import CORS
app=Flask(__name__)
CORS(app,resources={r"/api/*":{"origins":["http://localhost:3000"]}})
tasks=[{"id":1,"title":"Learn Flask","done":False}]

@app.route("/api/tasks",methods=["GET"])
def get_tasks(): return jsonify(data=tasks)

@app.route("/api/tasks",methods=["POST"])
def add_task():
    data=request.get_json(silent=True) or {}; title=data.get("title")
    if not isinstance(title,str) or not title.strip():
        return jsonify(error="title is required"),400
    task={"id":len(tasks)+1,"title":title.strip(),"done":False}
    tasks.append(task); return jsonify(data=task),201

if __name__=="__main__": app.run(debug=True)
