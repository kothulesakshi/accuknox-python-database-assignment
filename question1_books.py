
import requests
import sqlite3


url = "https://openlibrary.org/search.json?q=harry+potter"

response = requests.get(url)
data = response.json()


connection = sqlite3.connect("books.db")
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")


for book in data["docs"][:10]:

    title = book.get("title", "Unknown")
    author = book.get("author_name", ["Unknown"])[0]
    year = book.get("first_publish_year")

    cursor.execute("""
    INSERT INTO books (title, author, publication_year)
    VALUES (?, ?, ?)
    """, (title, author, year))

connection.commit()

cursor.execute("SELECT * FROM books")
books = cursor.fetchall()

print("Books stored in database:")

for book in books:
    print(book)

connection.close()
