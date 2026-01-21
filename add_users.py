import sqlite3

conn = sqlite3.connect('database.db')
c = conn.cursor()

users = [
    ("Mithilesh", "mithi@college.com", "1234", "faculty"),
    ("Kishore", "kishore@college.com", "1234", "student")
]

c.executemany(
    "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
    users
)

conn.commit()
conn.close()

print("Test users added")