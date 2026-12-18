
import csv
import sqlite3


connection = sqlite3.connect("users.db")
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")


with open("users.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    print("CSV Columns:", reader.fieldnames)

    for row in reader:
        name = row["name"].strip()
        email = row["email"].strip()

        cursor.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )

connection.commit()


cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("\nUsers stored in database:")

for user in users:
    print(user)

connection.close()
