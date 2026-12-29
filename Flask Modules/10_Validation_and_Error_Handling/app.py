from flask import Flask, request, jsonify, abort
app=Flask(__name__)

@app.errorhandler(404)
def not_found(error): return jsonify(error="Resource not found",status=404),404

@app.errorhandler(500)
def server_error(error): return jsonify(error="Unexpected server error"),500

@app.route("/api/orders",methods=["POST"])
def create_order():
    data=request.get_json(silent=True)
    if not isinstance(data,dict): return jsonify(error="JSON object required"),400
    errors={}
    if not isinstance(data.get("product"),str) or not data["product"].strip():
        errors["product"]="Required text field"
    if not isinstance(data.get("quantity"),int) or data["quantity"]<=0:
        errors["quantity"]="Must be a positive integer"
    if errors: return jsonify(error="Validation failed",fields=errors),400
    app.logger.info("Order request validated")
    return jsonify(message="Order accepted",data=data),201

@app.route("/private-error")
def private_error():
    app.logger.warning("Controlled demo error")
    abort(400,description="Example bad request")

if __name__=="__main__": app.run(debug=True)
