"""Fetch book records from Open Library, persist them in SQLite, and display them."""
import os
import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_PATH = "assignment.db"


def fetch_books(query: str = "python programming", limit: int = 10) -> list[dict]:
    response = requests.get(
        API_URL,
        params={"q": query, "limit": limit, "fields": "title,author_name,first_publish_year"},
        timeout=20,
    )
    response.raise_for_status()
    payload = response.json()

    books = []
    for item in payload.get("docs", []):
        authors = item.get("author_name") or ["Unknown"]
        books.append({
            "title": item.get("title") or "Untitled",
            "author": ", ".join(authors),
            "publication_year": item.get("first_publish_year"),
        })
    return books


def save_books(books: list[dict], db_path: str = DB_PATH) -> None:
    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER
            )
        """)
        connection.executemany(
            "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            [(b["title"], b["author"], b["publication_year"]) for b in books],
        )


def display_books(db_path: str = DB_PATH) -> None:
    with sqlite3.connect(db_path) as connection:
        rows = connection.execute(
            "SELECT title, author, publication_year FROM books ORDER BY id DESC LIMIT 10"
        ).fetchall()
    print("\\nLatest books saved in SQLite:")
    for title, author, year in rows:
        print(f"- {title} | {author} | {year if year is not None else 'Year unavailable'}")


if __name__ == "__main__":
    search_query = os.getenv("BOOK_QUERY", "python programming")
    try:
        records = fetch_books(search_query)
        if not records:
            print("The API returned no books. Try another BOOK_QUERY.")
        else:
            save_books(records)
            display_books()
            print(f"\\nSuccessfully saved {len(records)} book records.")
    except requests.RequestException as exc:
        print(f"API request failed: {exc}")
