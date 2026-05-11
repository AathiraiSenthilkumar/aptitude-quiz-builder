from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load notes
def load_data():

    with open("data/aptitude.txt", "r") as f:
        text = f.read()

    return text

# Split text
def split_text(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=20
    )

    chunks = splitter.split_text(text)

    return chunks

# Create vector DB
def create_vector_db(chunks):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = Chroma.from_texts(
        chunks,
        embeddings
    )

    return db

# Improved answer retrieval
def get_answer(db, query):

    docs = db.similarity_search_with_score(
        query,
        k=2
    )

    # Fallback handling
    if not docs:
        return {
            "answer": "No relevant answer found.",
            "source": "No source available",
            "score": 0
        }

    best_doc, score = docs[0]

    # Relevance check
    if score > 1.5:
        return {
            "answer": "Low confidence answer. Please refine your question.",
            "source": "Weak match",
            "score": score
        }

    return {
        "answer": best_doc.page_content,
        "source": "aptitude.txt",
        "score": round(score, 2)
    }