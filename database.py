import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("books.db", check_same_thread=False)
cursor = conn.cursor()

# Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER
)
""")
conn.commit()
