import streamlit as st
import requests

# ---------------- LOGIN ---------------- #

USERNAME = "admin"
PASSWORD = "1234"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("🔐 Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == USERNAME and password == PASSWORD:

            st.session_state.logged_in = True
            st.success("Login Successful")
            st.rerun()

        else:
            st.error("Invalid Username or Password")

# ---------------- MAIN APP ---------------- #

else:

    st.title("📚 Aptitude Quiz Builder")

    st.sidebar.success("Logged in as Admin")

    # Ask Questions
    st.header("💡 Ask Questions")

    query = st.text_input("Ask aptitude question")

    if st.button("Get Answer"):

        try:

            res = requests.get(
                f"http://127.0.0.1:8000/ask?query={query}"
            )

            data = res.json()

            st.success(data["answer"])

            st.info(f"📚 Source: {data['source']}")

            st.warning(
                f"🎯 Relevance Score: {data['relevance_score']}"
            )

        except:
            st.error("Backend Server Not Running")

    # Quiz Section
    st.header("📝 Generate Quiz")

    topic = st.selectbox(
        "Select Topic",
        ["Percentage", "Profit and Loss", "Time and Work"]
    )

    difficulty = st.selectbox(
        "Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    if st.button("Generate Quiz"):

        res = requests.get(
            f"http://127.0.0.1:8000/quiz?topic={topic}&difficulty={difficulty}"
        )

        data = res.json()

        for i, q in enumerate(data["questions"]):

            st.write(f"{i+1}. {q}")

    # History
    st.header("📜 History")

    if st.button("Show History"):

        res = requests.get(
            "http://127.0.0.1:8000/history"
        )

        data = res.json()

        for item in data["history"]:

            st.write(item)

    # Refresh DB
    st.header("♻️ Admin Refresh")

    if st.button("Refresh Database"):

        res = requests.get(
            "http://127.0.0.1:8000/refresh"
        )

        st.success(res.json()["message"])

    # Logout
    if st.button("Logout"):

        st.session_state.logged_in = False
        st.rerun()