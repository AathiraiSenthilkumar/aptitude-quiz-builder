# 🧪 TEST CASES AND VALIDATION

# 📌 Project Name

Aptitude Quiz Builder

Project Code: PRJ-140

---

# ✅ Test Case 1 — Backend Server

## Objective

Check whether FastAPI backend runs successfully.

## Input

```bash
uvicorn backend.main:app --reload
```

## Expected Output

Backend should start at:

```text
http://127.0.0.1:8000
```

## Result

✅ PASS

---

# ✅ Test Case 2 — Frontend Server

## Objective

Check whether Streamlit UI opens successfully.

## Input

```bash
streamlit run app.py
```

## Expected Output

Frontend opens at:

```text
http://localhost:8501
```

## Result

✅ PASS

---

# ✅ Test Case 3 — Question Answering

## Objective

Check whether system answers aptitude questions.

## Input

```text
What is profit?
```

## Expected Output

```text
Profit = Selling Price - Cost Price
```

## Result

✅ PASS

---

# ✅ Test Case 4 — Percentage Query

## Objective

Verify percentage topic retrieval.

## Input

```text
What is percentage?
```

## Expected Output

```text
Percentage means per hundred.
```

## Result

✅ PASS

---

# ✅ Test Case 5 — Time and Work Query

## Objective

Verify retrieval for Time and Work topic.

## Input

```text
What is time and work?
```

## Expected Output

```text
Work = Rate × Time
```

## Result

✅ PASS

---

# ✅ Test Case 6 — Quiz Generation

## Objective

Check quiz generation functionality.

## Input

Topic:
Percentage

Difficulty:
Easy

## Expected Output

Quiz questions generated successfully.

## Result

✅ PASS

---

# ✅ Test Case 7 — Difficulty Level

## Objective

Check difficulty selection.

## Input

Difficulty:
Hard

## Expected Output

Hard-level quiz generated.

## Result

✅ PASS

---

# ✅ Test Case 8 — Login Validation

## Objective

Check admin login system.

## Input

Username:
admin

Password:
1234

## Expected Output

Login successful.

## Result

✅ PASS

---

# ✅ Test Case 9 — Invalid Login

## Objective

Check invalid login handling.

## Input

Username:
wrong

Password:
wrong

## Expected Output

Invalid credentials message displayed.

## Result

✅ PASS

---

# ✅ Test Case 10 — History Storage

## Objective

Verify topic-wise history saving.

## Input

Ask multiple questions.

## Expected Output

Questions stored in history.

## Result

✅ PASS

---

# ✅ Test Case 11 — Empty Query

## Objective

Check fallback handling.

## Input

Empty question field

## Expected Output

Warning message displayed.

## Result

✅ PASS

---

# ✅ Test Case 12 — Database Refresh

## Objective

Verify admin refresh workflow.

## Input

Refresh database button

## Expected Output

Database reload successful.

## Result

✅ PASS

---

# 📊 Overall Validation

| Module | Status |
|---|---|
| Backend | ✅ Working |
| Frontend | ✅ Working |
| Retrieval QA | ✅ Working |
| Quiz Generator | ✅ Working |
| Login System | ✅ Working |
| History | ✅ Working |
| ChromaDB | ✅ Working |

---

# ✅ Conclusion

All major functionalities of the Aptitude Quiz Builder project were tested successfully.

The system performs:

- Retrieval-based question answering
- Quiz generation
- Difficulty handling
- Topic-wise history
- Login validation
- Database refresh workflow

successfully.