from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///orm_practice.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
db=SQLAlchemy(app); migrate=Migrate(app,db)

class Student(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    course=db.Column(db.String(100),nullable=False)

@app.route("/api/students",methods=["GET"])
def get_students():
    rows=db.session.execute(db.select(Student).order_by(Student.name)).scalars().all()
    return jsonify(data=[{"id":x.id,"name":x.name,"course":x.course} for x in rows])

@app.route("/api/students",methods=["POST"])
def add_student():
    data=request.get_json(silent=True) or {}
    if not data.get("name") or not data.get("course"):
        return jsonify(error="name and course required"),400
    row=Student(name=data["name"],course=data["course"])
    try:
        db.session.add(row); db.session.commit()
    except Exception:
        db.session.rollback(); app.logger.exception("Save failed")
        return jsonify(error="Could not save"),500
    return jsonify(id=row.id,name=row.name,course=row.course),201

@app.cli.command("create-tables")
def create_tables():
    with app.app_context(): db.create_all()
    print("Tables created.")

if __name__=="__main__": app.run(debug=True)
