# AccuKnox — Written Assignment Responses

Replace the contact details in the application form with your own. Review every answer and make sure you can explain it in an interview.

## Problem Statement 1

### 1. API Data Retrieval and Storage
**Implementation:** `src/books_api_sqlite.py`

The script sends a GET request to the Open Library Search API using Python Requests. It extracts the book title, author name and first publication year from the JSON response. It then creates a SQLite table if it does not already exist, inserts the records using parameterized SQL queries, and retrieves the latest records to display them. A timeout and HTTP error handling are included so network failures do not silently pass.

**Run:** `python src/books_api_sqlite.py`

### 2. Data Processing and Visualization
**Implementation:** `src/student_api.py` and `src/student_scores.py`

The FastAPI service exposes a `/students` endpoint that returns student names and test scores as JSON. The client requests that endpoint, validates the response, calculates the arithmetic mean using `sum(scores) / len(scores)`, and creates a bar chart with Matplotlib. A dashed horizontal line represents the class average.

**Run the API:** `uvicorn src.student_api:app --reload`

**Run the client in another terminal:** `python src/student_scores.py`

### 3. CSV Data Import to Database
**Implementation:** `src/csv_to_sqlite.py`

The script reads `data/users.csv` with Python's `csv.DictReader`, validates that the required `name` and `email` columns exist, and inserts valid rows into a SQLite `users` table. Parameterized SQL is used to avoid building SQL statements from raw input. The email column has a UNIQUE constraint, and `INSERT OR IGNORE` prevents duplicate email records from being inserted again.

**Run:** `python src/csv_to_sqlite.py`

### 4. Link to the most complex Python code
After pushing this repository to your GitHub account, use this link:
`https://github.com/<YOUR_GITHUB_USERNAME>/accuknox-ai-security-assignment`

Suggested file to highlight: `src/student_scores.py` (API integration, input validation, aggregation and chart generation).

### 5. Link to the most complex database code
Use the same repository link after pushing. Suggested files: `src/books_api_sqlite.py` and `src/csv_to_sqlite.py` (schema creation, parameterized inserts, uniqueness and retrieval).

---

## Problem Statement — Assignment 2

### 1. Self-rating (A/B/C)
- **LLM: B** — I understand the basic working concepts of large language models, prompting, tokenization at a conceptual level, inference and common use cases. I am continuing to deepen my knowledge of model internals and evaluation.
- **Deep Learning: B** — I have practical project experience with CNN-based image classification, model training and evaluation, and exposure to transfer learning.
- **AI: B** — I understand core AI concepts and have worked on an applied AI project. I can explain the problem, approach, model workflow and limitations.
- **Machine Learning: B** — I understand supervised learning, classification, training/validation, common evaluation metrics and overfitting at a foundational practical level.

### 2. High-level architecture of an LLM-based chatbot
A typical LLM chatbot can be designed with these components:

1. **User interface:** Accepts user messages through a web or mobile interface.
2. **Backend/API layer:** Authenticates the user, validates requests, manages sessions and applies rate limits.
3. **Conversation manager:** Maintains conversation history and constructs the prompt with relevant context.
4. **Safety and input controls:** Checks input for abuse, prompt injection and sensitive data according to the application's policy.
5. **Retrieval layer (for RAG):** Converts the query into an embedding, searches a vector database for relevant document chunks, and returns the best matches.
6. **Prompt builder:** Combines system instructions, conversation context and retrieved information within the model's context limit.
7. **LLM inference service:** Sends the prompt to a hosted or self-hosted language model and receives the generated response.
8. **Output validation and safety:** Checks the response, applies formatting and prevents unsupported or disallowed output where possible.
9. **Response delivery:** Streams or returns the answer to the UI.
10. **Observability and storage:** Records appropriate operational metrics, errors and feedback while protecting user data.

**Typical flow:** User → UI → Backend → Safety checks → Conversation manager/RAG retrieval → Prompt builder → LLM → Output checks → User.

For a production system, I would also consider HTTPS, secure secret management, access control, encryption, audit logging, monitoring, rate limiting, prompt-injection defenses and evaluation of answer quality and latency.

### 3. Vector databases and selection
A vector database stores numerical vector embeddings that represent the semantic meaning of text, images or other data. When a user submits a query, the application converts it into an embedding and searches for nearby vectors using similarity measures such as cosine similarity or dot product. This helps retrieve semantically relevant content even when the exact keywords do not match.

Vector databases are useful for semantic search, recommendation systems and Retrieval-Augmented Generation (RAG). Common options include FAISS, Chroma, Pinecone, Weaviate and Qdrant.

**My choice: Qdrant.** For a RAG chatbot, I would choose Qdrant because it supports vector similarity search, metadata/payload filtering and both self-hosted and managed deployment options. Metadata filtering is useful when results must be restricted by document type, user, access permission or date. It is a practical option that can start small and scale as requirements grow. The final choice would still depend on expected data size, latency, hosting, cost and operational requirements.

---

## Problem Statement — Assignment 3

### One-line project description
Built a CNN-based Pneumonia Detection System that classifies chest X-ray images as NORMAL or PNEUMONIA using deep learning.

### Three reasons I am proud of this project
1. **End-to-end ownership:** I worked on dataset preparation, image preprocessing, model development, training and evaluation, which helped me understand the complete machine-learning workflow.
2. **Practical technical learning:** I used Python, TensorFlow, Keras and CNN concepts, explored transfer learning with VGG16, and used Grad-CAM to inspect which image regions influenced model predictions.
3. **Real-world problem context:** The project explored how image classification could support medical-image analysis. I also learned that such a model is an experimental aid and must not be treated as a clinical diagnosis without rigorous validation and expert oversight.

