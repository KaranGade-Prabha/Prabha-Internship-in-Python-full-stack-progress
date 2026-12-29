from flask import Flask
from routes import students_bp
def create_app():
    app=Flask(__name__); app.register_blueprint(students_bp,url_prefix="/api")
    return app
app=create_app()
if __name__=="__main__": app.run(debug=True)
