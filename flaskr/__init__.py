import os
import sqlite3

from flask import Flask, request, redirect, render_template_string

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
    with sqlite3.connect(app.config["DATABASE"]) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                class_name TEXT NOT NULL,
                due_date TEXT NOT NULL,
                priority TEXT NOT NULL
            )
        """)
    with sqlite3.connect(app.config["DATABASE"]) as db:
        columns = db.execute("PRAGMA table_info(assignments)").fetchall()
        if "completed" not in [column[1] for column in columns]:
            db.execute(
                "ALTER TABLE assignments ADD COLUMN completed INTEGER NOT NULL DEFAULT 0"
            )

    @app.route("/complete/<int:assignment_id>", methods=["POST"])
    def complete(assignment_id):
        with sqlite3.connect(app.config["DATABASE"]) as db:
            db.execute(
                "UPDATE assignments SET completed = 1 WHERE id = ?",
                (assignment_id,),
            )
        return redirect("/")
    @app.route("/", methods=["GET", "POST"])
    def home():
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            class_name = request.form.get("class_name", "").strip()
            due_date = request.form.get("due_date", "")
            priority = request.form.get("priority", "Low")

            if title and class_name and due_date:
                with sqlite3.connect(app.config["DATABASE"]) as db:
                    db.execute(
                        """INSERT INTO assignments
                           (title, class_name, due_date, priority)
                           VALUES (?, ?, ?, ?)""",
                        (title, class_name, due_date, priority),
                    )

            return redirect("/")

        with sqlite3.connect(app.config["DATABASE"]) as db:
            db.row_factory = sqlite3.Row
            assignments = db.execute(
                "SELECT * FROM assignments WHERE completed = 0 ORDER BY due_date, id"            ).fetchall()

        return render_template_string("""
        <title>CampusFlow</title>
        <h1>CampusFlow</h1>
        <p>Your student assignment and activity planner.</p>
                <h2>Add Assignment</h2>
        <form method="post">            <p>
                <label>Assignment:
                    <input name="title" required>
                </label>
            </p>
            <p>
                <label>Class:
                    <input name="class_name" required>
                </label>
            </p>
            <p>
                <label>Due date:
                    <input type="date" name="due_date" required>
                </label>
            </p>
            <p>
                <label>Priority:
                    <select name="priority">
                        <option>Low</option>
                        <option>Medium</option>
                        <option>High</option>
                    </select>
                </label>
            </p>
            <button type="submit">Add Assignment</button>
        </form>
        <h2>Upcoming Assignments</h2>
        {% for assignment in assignments %}
            <p>
                {{ assignment.title }} —
                {{ assignment.class_name }} —
                {{ assignment.due_date }} —
                               {{ assignment.priority }}
            </p>
            <form method="post" action="/complete/{{ assignment.id }}">
                <button type="submit">Mark Complete</button>
            </form>
        {% else %}
            <p>No assignments added yet.</p>
        {% endfor %}        """, assignments=assignments)
    
    return app