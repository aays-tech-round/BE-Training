from flask import Flask
from models.model import db
from config import Config

from controllers.user_controller import user_bp
from controllers.form_controller import form_bp
from controllers.section_controller import section_bp
from controllers.question_controller import question_bp
from controllers.response_controller import response_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(user_bp)
app.register_blueprint(form_bp)
app.register_blueprint(section_bp)
app.register_blueprint(question_bp)
app.register_blueprint(response_bp)

@app.route('/')
def home():
    return {"message": "Flask ORM API with controllers Running!"}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  
    app.run(debug=True)


