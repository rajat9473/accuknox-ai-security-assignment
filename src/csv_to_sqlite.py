"""Import user records from CSV into SQLite using parameterized SQL."""
import csv
import sqlite3
from pathlib import Path

CSV_PATH = Path("data/users.csv")
DB_PATH = "assignment.db"


def import_users() -> int:
    with CSV_PATH.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        required = {"name", "email"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError("CSV must contain 'name' and 'email' columns.")
        rows = [(row["name"].strip(), row["email"].strip()) for row in reader]
        rows = [(name, email) for name, email in rows if name and email]

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)
        connection.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", rows
        )
        saved = connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    print(f"Processed {len(rows)} CSV rows. Total users currently in database: {saved}")
    with sqlite3.connect(DB_PATH) as connection:
        for row in connection.execute("SELECT id, name, email FROM users ORDER BY id"):
            print(row)
    return len(rows)


if __name__ == "__main__":
    import_users()
