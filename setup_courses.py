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
    ("ISO63", "INFRORMATON SYSTEMS ETHICS AND PRACTISE"),
    ("IS052", "COMPUTER FUNDAMENTALS AND APPLICATIONS"),
    ("IS078", "COMPUTER NETWORKS"),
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