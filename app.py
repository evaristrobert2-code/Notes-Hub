import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for ,send_from_directory, session
import os,time
from werkzeug.utils import secure_filename
from flask import send_from_directory
from flask import session
app = Flask(__name__)
from secret import ADMIN_PASSWORD, SECRET_KEY
app.secret_key = SECRET_KEY
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.config["UPLOAD_FOLDER"] = os.path.join(BASE_DIR,"uploads")
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
app.config["MAX_CONTENT_LENGTH"] = 10* 1024 * 1024
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.db")

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
         conn.execute("""
         CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT NOT NULL,
        name TEXT NOT NULL
              )
         """)
         conn.execute("""
         CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        course TEXT NOT NULL,
        course_id INTEGER,
        filename TEXT
             )
      """)
init_db()
@app.route("/")
def index():
    with get_db() as conn:
        q= request.args.get("q", "").strip()
        if q:
            notes = conn.execute(
                "SELECT * FROM notes WHERE title LIKE ? OR course LIKE ? ORDER BY id DESC",
                (f"%{q}%",f"%{q}%")
            ).fetchall()
        else:
            notes = conn.execute("SELECT* FROM notes ORDER BY id DESC").fetchall()
        courses = conn.execute("SELECT id , code , name FROM courses")
    return render_template("index.html", notes=notes,courses=courses)
@app.route("/course/<int:course_id>")
def course_page(course_id):
    with get_db()as conn:
        course =conn.execute(
            "SELECT id,code,name FROM courses WHERE id = ?",
            (course_id,)
        ).fetchone()
        if course is None:
            return "Course not found", 404
        notes = conn.execute(
            "SELECT * FROM notes WHERE course_id = ? ORDER BY id DESC",
       (course_id,)
        ).fetchall()
    return render_template("course.html", course=course, notes=notes)


@app.route("/login", methods=["GET","POST"])
def login():
    error = None
    if request.method == "POST":
        if request.form.get("password")== ADMIN_PASSWORD:
            session["admin"]= True
            return redirect(url_for("add_note"))
        error = "Wrong password"
    return render_template("login.html", error=error)
@app.route("/add", methods=["GET", "POST"])
def add_note():
    if not session.get("admin"):
        return redirect(url_for("login"))
    if request.method == "POST":
        title = request.form["title"].strip()
        course_id = request.form["course_id"]
        file = request.files.get("file")
        filename = None
        if file and file.filename:
            if not file.filename.lower().endswith(".pdf"):
                return "ONLY PDF files are allowed", 400
            filename = str(int(time.time())) + "_"+ secure_filename(file.filename)
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        if title and course_id:
            with get_db() as conn:
                row = conn.execute(
                    "SELECT code FROM courses WHERE id = ?", (course_id,)
                ).fetchone()
                conn.execute(
                    "INSERT INTO notes (title, course, course_id,filename) VALUES (?, ?, ?,?)",
                    (title, row["code"], course_id,filename)
                )
        return redirect(url_for("index"))
    with get_db() as conn:
        courses = conn.execute("SELECT id, code, name FROM courses").fetchall()
    return render_template("add.html", courses=courses)
@app.route("/files/<name>")
def get_file(name):
    return send_from_directory(app.config["UPLOAD_FOLDER"],name, as_attachment=False)
init_db()

if __name__ == '__main__':
     app.run(debug=True)