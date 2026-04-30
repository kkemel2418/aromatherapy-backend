from flask import Flask
from flask_cors import CORS
from config import Config
from models import db
from routes.essential_oils import essential_oils_bp
from routes.blends import blends_bp
from routes.users import users_bp
from routes.usage_history import usage_history_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)
db.init_app(app)

app.register_blueprint(essential_oils_bp)
app.register_blueprint(blends_bp)
app.register_blueprint(users_bp)
app.register_blueprint(usage_history_bp)

@app.route("/")
def home():
    return {"message": "Aromatherapy App API is working!"}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)