# AccuKnox AI Security Engineer Trainee — Assignment

This repository contains runnable solutions for Assignment 1 and written responses for Assignments 2 and 3.

## Requirements
- Python 3.10+
- Internet connection for the Open Library API task

## Setup
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Assignment 1

### Task 1 — Fetch books from a REST API, save to SQLite, display records
Run:
```bash
python src/books_api_sqlite.py
```
The script calls the Open Library Search API, stores title, author and publication year in `assignment.db`, then prints the saved records. The search term can be changed with `BOOK_QUERY`.

### Task 2 — Fetch student scores from an API, calculate average, create chart
Start the sample REST API in terminal 1:
```bash
uvicorn src.student_api:app --reload
```
Then in terminal 2:
```bash
python src/student_scores.py
```
The client fetches student scores from `http://127.0.0.1:8000/students`, calculates the class average and saves a bar chart to `data/student_scores.png`. To use another API, set `STUDENT_API_URL` to an endpoint that returns a JSON array of objects with `name` and `score` fields.

### Task 3 — Import CSV into SQLite
Run:
```bash
python src/csv_to_sqlite.py
```
It reads `data/users.csv`, creates a `users` table and inserts the rows using parameterized SQL. It also prints the inserted records.

## Assignment 2 — Written responses
See `ASSIGNMENT_ANSWERS.md` for the self-rating, LLM chatbot architecture and vector database selection.

## Assignment 3 — Project response
The project description and three reasons are included in `ASSIGNMENT_ANSWERS.md`.

## Notes
- The Open Library endpoint is a public API; network access is required for Task 1.
- Task 2 includes a small FastAPI service so the API integration can be run and demonstrated locally without depending on an undocumented third-party student-score API.
- Do not commit secrets, API keys, virtual environments or generated database files.
