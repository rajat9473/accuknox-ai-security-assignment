# AccuKnox AI Security Engineer Trainee — Assignment

This repository contains runnable Python solutions for Assignment 1 and written responses for Assignments 2 and 3.

## Requirements
- Python 3.10+
- Internet connection for the Open Library API task
- `requests` package

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Assignment 1

### Task 1 — Fetch books from a REST API, save to SQLite, display records
```powershell
python src/books_api_sqlite.py
```
The script calls the Open Library Search API, stores title, author and publication year in `assignment.db`, then prints the saved records.

### Task 2 — Fetch student scores from an API, calculate average, create chart

Open Terminal 1 and start the local REST API:
```powershell
python src/student_api.py
```

Keep it running. Open Terminal 2 and run:
```powershell
python src/student_scores.py
```

The client fetches student scores from `http://127.0.0.1:8000/students`, calculates the class average and creates `data/student_scores.svg`. The current sample contains six students and produces an average score of 84.83.

**Implementation note:** This task uses Python's built-in `http.server` and `urllib` modules and creates an SVG chart directly. It does not require FastAPI, Uvicorn, Matplotlib or Pandas.

### Task 3 — Import CSV into SQLite
```powershell
python src/csv_to_sqlite.py
```
The script reads `data/users.csv`, creates a `users` table and inserts rows using parameterized SQL. It prints the inserted records.

## Assignment 2 and Assignment 3
See `ASSIGNMENT_ANSWERS.md` for the LLM chatbot architecture, vector database selection, self-rating and AI Resume Builder project response.

## Video walkthrough
See `VIDEO_SCRIPT.md` for a concise walkthrough script. Update it if you change the final project or implementation.

## Notes
- The Open Library endpoint is a public API; network access is required for Task 1.
- The student API runs locally and is intended to demonstrate REST API retrieval and data processing.
- Do not commit secrets, API keys, virtual environments or generated database files.
