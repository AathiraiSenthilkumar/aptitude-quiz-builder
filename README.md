# 📚 Aptitude Quiz Builder

## 📌 Project Description

Aptitude Quiz Builder is a GenAI-based web application developed using FastAPI, Streamlit, LangChain, and ChromaDB.

This system helps users:

- Ask aptitude-related questions
- Generate quizzes from topics
- Select difficulty levels
- Store quiz history
- Retrieve answers using AI-based search

The project uses Retrieval-Augmented Generation (RAG) concepts with vector databases.

---

# 🚀 Features

## ✅ Question Answering

Users can ask aptitude questions like:

- What is profit?
- What is percentage?
- Explain ratio

The system retrieves answers from stored notes.

---

## ✅ Quiz Generation

The application generates quizzes from selected topics.

Example topics:

- Percentage
- Profit and Loss
- Time and Work

---

## ✅ Difficulty Levels

Users can choose:

- Easy
- Medium
- Hard

---

## ✅ Login System

Admin login is added for basic access control.

Username:
admin

Password:
1234

---

## ✅ Topic-wise History

The system stores previous user questions and answers.

---

## ✅ Retrieval-Based QA

The project uses vector similarity search to retrieve relevant answers.

---

## ✅ Vector Database

ChromaDB is used for storing embeddings.

---

## ✅ Admin Refresh Workflow

Admin can refresh the database after updating notes.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| FastAPI | Backend API |
| Streamlit | Frontend UI |
| LangChain | AI Retrieval Framework |
| ChromaDB | Vector Database |
| HuggingFace | Embeddings Model |

---

# 📁 Folder Structure

```text
PROJECT/
│
├── backend/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── utils/
│   ├── loader.py
│   ├── history.py
│   ├── evaluator.py
│   └── quiz_generator.py
│
├── data/
│   └── aptitude.txt
│
├── requirements.txt
│
└── README.md
```

---

# ⚙️ Installation Steps

## Step 1 — Install Python

Download Python:

https://www.python.org/downloads/

---

## Step 2 — Install Required Packages

Open terminal inside PROJECT folder:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Backend

Open terminal:

```bash
uvicorn backend.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

---

# ▶️ Run Frontend

Open another terminal:

```bash
cd frontend
streamlit run app.py
```

Frontend runs at:

```text
http://localhost:8501
```

---

# 🧪 Sample Test Queries

Try these questions:

```text
What is profit?
What is percentage?
Explain ratio
What is time and work?
```

---

# 📊 Project Workflow

1. Load aptitude notes
2. Split text into chunks
3. Create embeddings
4. Store embeddings in ChromaDB
5. Retrieve relevant answers
6. Display answer in Streamlit UI

---

# 🔐 Login Credentials

| Username | Password |
|---|---|
| admin | 1234 |

---

# 🎯 Future Improvements

- OpenAI API Integration
- Leaderboard
- Analytics Dashboard
- PDF Quiz Export
- Timer-Based Quiz
- Student Authentication

---

# 👩‍💻 Author

## AATHIRAI S S

Department: Information Technology

Project Code: PRJ-140

College: PSVPEC

---

# ✅ Conclusion

This project demonstrates the implementation of:

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Semantic Search
- Quiz Generation
- AI-powered Question Answering

using FastAPI, LangChain, Streamlit, and ChromaDB.