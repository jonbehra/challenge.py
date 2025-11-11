from fastapi import FastAPI, HTTPException
from models import Book
import sqlite3

app = FastAPI()

conn = sqlite3.connect("books.db", check_same_thread=False)
cursor = conn.cursor()

@app.post("/books/")
def add_book(book: Book):
    cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", 
                   (book.title, book.author, book.year))
    conn.commit()
    return {"message": "Book added successfully"}

@app.get("/books/")
def get_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    return [{"id": b[0], "title": b[1], "author": b[2], "year": b[3]} for b in books]

@app.get("/books/{book_id}")
def get_book(book_id: int):
    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()
    if book:
        return {"id": book[0], "title": book[1], "author": book[2], "year": book[3]}
    else:
        raise HTTPException(status_code=404, detail="Book not found")
