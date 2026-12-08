from flask import Flask, jsonify
from routes.product_routes import product_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(product_bp)
    
    @app.route("/", methods=["GET"])
    def health_check():
        return jsonify({"message": "RevoShop API is running"}), 200
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)