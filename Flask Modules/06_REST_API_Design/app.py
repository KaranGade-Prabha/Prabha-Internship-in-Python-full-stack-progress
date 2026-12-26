from flask import Flask, request, jsonify, abort
app = Flask(__name__)
items = [{"id":1,"name":"Notebook","price":50},{"id":2,"name":"Pen","price":10}]
next_id = 3

@app.route("/api/items", methods=["GET"])
def list_items():
    search = request.args.get("search","").lower()
    limit = min(max(request.args.get("limit",10,type=int),1),50)
    offset = max(request.args.get("offset",0,type=int),0)
    found = [x for x in items if search in x["name"].lower()]
    return jsonify(data=found[offset:offset+limit],
                   meta={"total":len(found),"limit":limit,"offset":offset})

@app.route("/api/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((x for x in items if x["id"] == item_id), None)
    if item is None: abort(404)
    return jsonify(data=item)

@app.route("/api/items", methods=["POST"])
def create_item():
    global next_id
    data = request.get_json(silent=True) or {}
    if not isinstance(data.get("name"),str) or not data["name"].strip():
        return jsonify(error="name is required"), 400
    if not isinstance(data.get("price"),(int,float)) or data["price"] < 0:
        return jsonify(error="price must be a non-negative number"), 400
    item={"id":next_id,"name":data["name"].strip(),"price":data["price"]}
    next_id += 1
    items.append(item)
    return jsonify(data=item), 201

@app.route("/api/items/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    item=next((x for x in items if x["id"]==item_id),None)
    if item is None: abort(404)
    data=request.get_json(silent=True) or {}
    if not isinstance(data.get("name"),str) or not isinstance(data.get("price"),(int,float)):
        return jsonify(error="name and numeric price required"),400
    item.update(name=data["name"],price=data["price"])
    return jsonify(data=item)

@app.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item=next((x for x in items if x["id"]==item_id),None)
    if item is None: abort(404)
    items.remove(item)
    return "",204

if __name__ == "__main__":
    app.run(debug=True)
