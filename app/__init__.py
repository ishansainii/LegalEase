from flask import Flask
from config import Config
from app.models import model_manager

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize models
    # We do this within app context or just before running, 
    # but here we just pass the config to the manager.
    # Note: Loading models can be heavy, so be aware of startup time.
    with app.app_context():
        model_manager.initialize(app.config)

    from app.routes import bp as main_bp
    app.register_blueprint(main_bp)

    return app
