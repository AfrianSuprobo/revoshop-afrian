from flask import Flask, jsonify # Import Flask and jsonify for creating the app and handling JSON responses
from sqlalchemy import text # Import text for executing raw SQL queries
from config import Config # Import the configuration settings for the Flask app
from extensions import db, migrate # Import the database and migration extensions
import models # noqa: F401 - ensure Flask-Migrate detects all models
from routes import product_bp, user_bp # Import the route Blueprints for products and users

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize SQLAlchemy and Flask-Migrate
    db.init_app(app)
    migrate.init_app(app, db)

    # Register route Blueprints
    app.register_blueprint(product_bp)
    app.register_blueprint(user_bp)

    @app.route("/", methods=["GET"])
    def health_check():
        # Live DB verification query
        db.session.execute(text("SELECT 1"))
        return jsonify({"message": "RevoShop API and database connected"}), 200
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
    