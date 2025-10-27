# Lab 15 – Task 2: Library Book Management API
# ---------------------------------------------------------------
# Objectives:
# • Build a RESTful API to manage library books
# • Implement CRUD + partial update operations
# • Handle invalid requests with proper error handling
# ---------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

# Initialize FastAPI app
app = FastAPI(
    title="Library Book Management API",
    description="A RESTful API for managing books in a library",
    version="1.0"
)

# Pydantic model for book data
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int
    available: bool = True  # Default: available

# In-memory "database" for storing books
books_db = {}

# ---------------------------------------------------------------
# GET /books → Retrieve all books
# ---------------------------------------------------------------
@app.get("/books", summary="Retrieve all books")
def get_books():
    return {"books": list(books_db.values())}

# ---------------------------------------------------------------
# POST /books → Add a new book
# ---------------------------------------------------------------
@app.post("/books", summary="Add a new book")
def add_book(book: Book):
    if book.id in books_db:
        raise HTTPException(status_code=400, detail="Book ID already exists")
    books_db[book.id] = book.dict()
    return {"message": "Book added successfully", "book": book}

# ---------------------------------------------------------------
# GET /books/{id} → Get details of a specific book
# ---------------------------------------------------------------
@app.get("/books/{id}", summary="Get details of a specific book")
def get_book(id: int):
    if id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    return books_db[id]

# ---------------------------------------------------------------
# PATCH /books/{id} → Update partial book details
# ---------------------------------------------------------------
@app.patch("/books/{id}", summary="Update partial book details")
def update_book_partial(id: int, book_update: dict):
    if id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Update only specified fields
    for key, value in book_update.items():
        if key in books_db[id]:
            books_db[id][key] = value
    return {"message": "Book details updated successfully", "book": books_db[id]}

# ---------------------------------------------------------------
# DELETE /books/{id} → Remove a book
# ---------------------------------------------------------------
@app.delete("/books/{id}", summary="Remove a book")
def delete_book(id: int):
    if id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    del books_db[id]
    return {"message": f"Book with ID {id} deleted successfully"}
