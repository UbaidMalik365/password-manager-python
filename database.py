import sqlite3

# Connect database
conn = sqlite3.connect("passwords.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS passwords (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    website TEXT NOT NULL,
    username TEXT NOT NULL,
    password BLOB NOT NULL
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")