import os

from flask import Flask


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY="dev",
        DATABASE=os.path.join(app.instance_path, "flaskr.sqlite"),
    )

    if test_config is None:
        app.config.from_pyfile("config.py", silent=True)
    else:
        app.config.from_mapping(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    @app.route("/hello")
    def hello():
        return "Hello, World!"

    @app.route("/")
    def home():
        return """
        <title>CampusFlow</title>
        <h1>CampusFlow</h1>
        <p>Your student assignment and activity planner.</p>
        <h2>Upcoming Assignments</h2>
        <p>No assignments added yet.</p>
        """

    return app