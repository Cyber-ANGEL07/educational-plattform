import sqlite3

#connecting to the same database
conn = sqlite3.connect("contact.db")
c = conn.cursor()

#creatinf courses table
c.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    level TEXT NOT NULL,
    duration TEXT NOT NULL

)
""")

c.execute("ALTER TABLE courses ADD COLUMN image TEXT")


conn.commit()
conn.close()

print("Courses table creted successfully!")