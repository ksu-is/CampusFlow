import os

from flask import Flask


def create_app(test_config=None):
    # Create and configure the app.
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY="dev",
        DATABASE=os.path.join(app.instance_path, "flaskr.sqlite"),
    )

    if test_config is None:
        # Load configuration if the file exists.
        app.config.from_pyfile("config.py", silent=True)
    else:
        # Use the supplied test configuration.
        app.config.from_mapping(test_config)

    # Create the instance folder.
    os.makedirs(app.instance_path, exist_ok=True)

    # Connect /hello to this function.
    @app.route("/hello")
    def hello():
        return "Hello, World!"

    return app