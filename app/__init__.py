from flask import Flask, jsonify
from flask_cors import CORS

from app.rectangle.routes import rectangle_bp

def create_app():
    app = Flask(__name__)

    CORS(app)


    @app.route("/")
    def home():
        return jsonify({
            "message": "Flask API running"
        })

    app.register_blueprint(rectangle_bp)

    return app