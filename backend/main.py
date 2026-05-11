from fastapi import FastAPI

from utils.loader import (
    load_data,
    split_text,
    create_vector_db,
    get_answer
)

from utils.quiz_generator import generate_quiz
from utils.history import save_history, get_history
from utils.evaluator import improve_query

app = FastAPI()

# Initial DB creation
text = load_data()
chunks = split_text(text)
db = create_vector_db(chunks)

# Home
@app.get("/")
def home():

    return {
        "message": "Aptitude Quiz Builder Running"
    }

# Ask Question
@app.get("/ask")
def ask(query: str):

    improved_query = improve_query(query)

    result = get_answer(db, improved_query)

    save_history(query, result["answer"])

    return {
        "question": query,
        "improved_query": improved_query,
        "answer": result["answer"],
        "source": result["source"],
        "relevance_score": result["score"]
    }

# Generate Quiz
@app.get("/quiz")
def quiz(topic: str, difficulty: str):

    questions = generate_quiz(
        topic,
        difficulty
    )

    return {
        "questions": questions
    }

# History
@app.get("/history")
def history():

    return {
        "history": get_history()
    }

# Admin Refresh API
@app.get("/refresh")
def refresh_database():

    global db

    text = load_data()

    chunks = split_text(text)

    db = create_vector_db(chunks)

    return {
        "message": "Database refreshed successfully"
    }