import sqlite3
conn = sqlite3.connect("notes.db")

conn.execute(
    "ALTER TABLE notes ADD COLUMN course_id INTEGER REFERENCES courses(id)"
)
conn.commit()

for col in conn.execute("PRAGMA table_info(notes)"):
    print(col)
conn.close()