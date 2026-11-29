import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.db")

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            course TEXT NOT NULL
            )
        """)
@app.route("/")
def index():
    with get_db() as conn:
        notes = conn.execute("SELECT * FROM notes ORDER BY id DESC ").fetchall()
        courses = conn.execute("SELECT id , code , name FROM courses")
    return render_template("index.html", notes=notes,courses=courses)

@app.route("/add", methods=["GET", "POST"])
def add_note():
    if request.method == "POST":
        title = request.form["title"].strip()
        course_id = request.form["course_id"]
        if title and course_id:
            with get_db() as conn:
                row = conn.execute(
                    "SELECT code FROM courses WHERE id = ?", (course_id,)
                ).fetchone()
                conn.execute(
                    "INSERT INTO notes (title, course, course_id) VALUES (?, ?, ?)",
                    (title, row["code"], course_id),
                )
        return redirect(url_for("index"))
    return render_template("add.html")

init_db()

if __name__ == '__main__':
     app.run(debug=True)