from flask import Flask
from flask_jwt_extended import JWTManager
from config import Config
from routes.record_management import records_blp
from routes.dashboard_routes import dashboard_bp
from routes.user_management_route import users_blp
from extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    print("DEBUG: JWT_TOKEN_LOCATION is:", app.config.get("JWT_TOKEN_LOCATION"))
    print("DEBUG: Loaded Config Keys:", [k for k in app.config.keys() if "JWT" in k])
    # Initialize Extensions
    db.init_app(app)
    JWTManager(app)  # Added to handle JWT logic

    # Register Blueprints
    # app.register_blueprint(api_bp)

    app.register_blueprint(records_blp)
    app.register_blueprint(users_blp)
    app.register_blueprint(dashboard_bp)


    return app


# Move this OUTSIDE the function so it actually runs
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)