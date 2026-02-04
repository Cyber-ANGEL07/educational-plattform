import sqlite3

# Connect to database (will create if it doesn't exist)
conn = sqlite3.connect('contact.db')
c = conn.cursor()

# Create a table to store contact form submissions
c.execute('''
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
)
''')

conn.commit()
conn.close()
print("Database created successfully!")
