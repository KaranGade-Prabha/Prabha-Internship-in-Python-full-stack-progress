from flask import Flask,request,jsonify
def create_app():
    app=Flask(__name__)
    @app.route("/health")
    def health(): return jsonify(status="ok")
    @app.route("/api/add",methods=["POST"])
    def add():
        data=request.get_json(silent=True) or {}
        a,b=data.get("a"),data.get("b")
        if not isinstance(a,(int,float)) or not isinstance(b,(int,float)):
            return jsonify(error="a and b must be numbers"),400
        return jsonify(result=a+b)
    return app
app=create_app()
if __name__=="__main__": app.run(debug=True)
