import sqlite3
from werkzeug.security import generate_password_hash

username = "principal"
password = "admin123"   # change later

hashed_password = generate_password_hash(password)

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    (username, hashed_password)
)

conn.commit()
conn.close()

print("User added successfully")
