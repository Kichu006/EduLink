import sqlite3

conn = sqlite3.connect('database.db')
c = conn.cursor()

# Create Users table
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT CHECK(role IN ('faculty','student')) NOT NULL
)
''')

# Create Posts table
c.execute('''
CREATE TABLE IF NOT EXISTS posts (
    post_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    faculty_id INTEGER,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(faculty_id) REFERENCES users(user_id)
)
''')

# Create Post_Views table
c.execute('''
CREATE TABLE IF NOT EXISTS post_views (
    view_id INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id INTEGER,
    student_id INTEGER,
    read_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(post_id) REFERENCES posts(post_id),
    FOREIGN KEY(student_id) REFERENCES users(user_id)
)
''')

conn.commit()
conn.close()
print("Database created!")
