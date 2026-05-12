from flask import Flask

from config import Config
from hospital_receptionist.database import initialize_database_with_fallback
from hospital_receptionist.routes import main_blueprint


def create_app() -> Flask:
    app = Flask(
        __name__,
        instance_relative_config=True,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(Config)

    app.config["DATABASE_PATH"] = initialize_database_with_fallback(app.config["DATABASE_PATH"])

    app.register_blueprint(main_blueprint)
    return app
