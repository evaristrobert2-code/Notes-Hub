import sqlite3

conn = sqlite3.connect("notes.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL
)
""")
courses = [
    ("ISO63", "INFORMATION SYSTEMS ETHICS AND PRACTISE"),
    ("IS052", "COMPUTER FUNDAMENTALS & APPLICATIONS"),
    ("IS078", "FOUNDATIONS OF COMPUTER NETWORKS"),
    ("IS076", "INTRO TO COMPUTER PROGRAMMING IN C"),
    ("IS064", "INTRO TO COMPUTER ARCHITECTURE & ORGANISATION"),
    ("IS080","COMMUNICATION SKILLS")
]
for code, name in courses:
    conn.execute(
    "INSERT OR IGNORE INTO courses (code, name) VALUES (?, ?)",
(code,name),
    )
conn.commit()

for row in conn.execute("SELECT * FROM courses"):
    print(row)

conn.close()