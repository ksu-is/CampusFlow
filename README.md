# CampusFlow

## About
CampusFlow is a Python and Flask student planner for college students.
It helps users organize assignments in one place.

## Current Features
- Add assignments with a title, class, due date, and priority.
- View added assignments on the home page.
- Save and load assignments using SQLite.

## Planned Features
- Mark assignments complete.
- Sort assignments by due date.
- Add campus activities with dates and times.
- Edit and delete tasks.

## Developer
Sage Moore — working alone.

## Tools
Python, Flask, and SQLite.

## How to Run on macOS
Install Python 3 and open a terminal in the CampusFlow project folder.

Create a virtual environment:
```bash
python3 -m venv .venv
```

Activate it:
```bash
source .venv/bin/activate
```

Install the requirements:
```bash
python -m pip install -r requirements.txt
```

Start the app:
```bash
python -m flask --app flaskr run --debug
```

Open http://127.0.0.1:5000/ in your browser.

To stop the app, press Control + C in the terminal.

## Saved Data
The app creates its SQLite database in the instance folder.
Assignments remain saved after restarting the app.
The database is excluded from GitHub by .gitignore.

## Tutorial
https://flask.palletsprojects.com/en/stable/tutorial/

## Project Status
The home page, assignment form, assignment display, and SQLite saving
are implemented. Task completion and due-date sorting are still planned.

## License
MIT License.

## AI Acknowledgment
I used AI to help draft documentation