# AccuKnox — AI Security Engineer Trainee Assignment

## Problem Statement 1

### 1. API Data Retrieval and Storage
**Implementation:** `src/books_api_sqlite.py`

The script sends a GET request to the Open Library Search API using Python Requests. It extracts each book's title, author name and first publication year from the JSON response. It creates a SQLite table if it does not already exist, inserts the records using parameterized SQL queries, and retrieves the saved records for display. A request timeout and HTTP error handling are included.

**Run:** `python src/books_api_sqlite.py`

### 2. Data Processing and Visualization
**Implementation:** `src/student_api.py` and `src/student_scores.py`

I created a small REST endpoint using Python's built-in `http.server` module. It returns student names and scores as JSON at `/students`. A separate Python client calls this endpoint using `urllib`, validates and reads the response, calculates the arithmetic mean, and generates an SVG bar chart. The chart includes a dashed horizontal line showing the class average.

**Run the API in Terminal 1:** `python src/student_api.py`

**Run the client in Terminal 2:** `python src/student_scores.py`

**Verified result:** 6 student records processed; class average 84.83; chart saved as `data/student_scores.svg`.

### 3. CSV Data Import to Database
**Implementation:** `src/csv_to_sqlite.py`

The script reads `data/users.csv` with Python's `csv.DictReader`, checks that the required `name` and `email` columns exist, and inserts valid rows into a SQLite `users` table. It uses parameterized SQL statements, a UNIQUE constraint on email, and `INSERT OR IGNORE` to avoid inserting duplicate email addresses.

**Run:** `python src/csv_to_sqlite.py`

### 4. Link to the most complex Python code
**Repository:** https://github.com/rajat9473/accuknox-ai-security-assignment

Suggested file to highlight: `src/student_scores.py`, because it calls a REST endpoint, parses and validates JSON data, calculates an average, and generates a chart.

### 5. Link to the most complex database code
**Repository:** https://github.com/rajat9473/accuknox-ai-security-assignment

Suggested files: `src/books_api_sqlite.py` and `src/csv_to_sqlite.py`, which demonstrate SQLite table creation, parameterized inserts, a uniqueness constraint, and data retrieval.

---

## Problem Statement — Assignment 2

### 1. Self-rating (A/B/C)

- **LLM: B** — I understand the fundamentals of large language models, prompt design, inference and common application patterns. I have worked with AI integration in an application and am continuing to deepen my understanding of model internals and evaluation.
- **Deep Learning: B** — I understand neural-network fundamentals and have practical exposure to model-based AI workflows through academic and personal projects.
- **AI: B** — I understand core AI concepts and have applied AI capabilities in a software project, including AI-assisted resume analysis and recommendations.
- **Machine Learning: B** — I understand supervised-learning fundamentals, classification, training and validation concepts, common evaluation metrics, and overfitting at a foundational level.

### 2. High-level architecture of an LLM-based chatbot

A typical LLM-based chatbot can be designed with the following components:

1. **User interface:** Accepts messages through a web or mobile application.
2. **Backend/API layer:** Authenticates users, validates requests, manages sessions and applies rate limits.
3. **Conversation manager:** Maintains relevant conversation history and prepares context for the next request.
4. **Security and input controls:** Validates input, protects against prompt injection and abuse, and avoids exposing secrets or unauthorized data.
5. **Retrieval layer (RAG, when required):** Converts the query into an embedding, searches a vector database for relevant document chunks, and retrieves only content the user is authorized to access.
6. **Prompt builder:** Combines system instructions, conversation context and retrieved information within the model's context limit.
7. **LLM inference service:** Sends the prepared prompt to a hosted or self-hosted language model and receives the generated response.
8. **Output validation and safety:** Checks the response, applies formatting, and filters unsafe or unsupported output where appropriate.
9. **Response delivery:** Returns or streams the answer to the user interface.
10. **Monitoring and storage:** Records operational metrics, errors and user feedback while following data-minimization and privacy requirements.

**Typical flow:** User → UI → Backend/API → Authentication and input validation → Conversation manager → Optional RAG retrieval → Prompt builder → LLM → Output validation → User.

For a production application, I would also consider HTTPS, secure secret management, role-based access control, encryption, audit logging, monitoring, rate limiting, prompt-injection defenses, and regular testing of answer quality, security and latency.

### 3. Vector databases and selection

A vector database stores numerical embeddings that represent the semantic meaning of text, images or other data. An application converts a user's query into an embedding and searches for nearby vectors using a similarity measure such as cosine similarity or dot product. This can retrieve relevant information even when the exact query words do not appear in the stored documents.

Vector databases are useful for semantic search, recommendation systems and Retrieval-Augmented Generation (RAG). Examples include FAISS, Chroma, Pinecone, Weaviate and Qdrant.

**My choice: Qdrant.** I would choose Qdrant for a RAG chatbot because it supports vector similarity search and metadata filtering. Metadata filters can restrict retrieval by attributes such as document type, tenant, access permissions or date. It can be self-hosted or used as a managed service. The final choice would depend on data volume, latency, deployment requirements, cost and operational capacity.

---

## Problem Statement — Assignment 3

### Project link
**AI Resume Builder live demo:** https://ai-resume-builder-tau-two.vercel.app/

### Three lines on why this project was hard

1. Building the end-to-end application required integrating a React frontend with a Node.js/Express backend and MongoDB, while keeping API communication and data handling reliable.
2. Implementing resume PDF parsing and analysis, ATS scoring, missing-skill identification and AI-generated improvement suggestions required handling different resume formats and turning extracted information into useful feedback.
3. Connecting the AI analysis workflow with the application, handling invalid or incomplete inputs, and presenting clear, actionable results in a responsive interface made the project challenging.

