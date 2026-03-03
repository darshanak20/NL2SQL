# 🧠 LLM-Powered Natural Language to SQL API

An AI-powered backend system that converts natural language queries into executable SQL statements using a Large Language Model (LLM), validates them for safety, and executes them on a SQLite database.

This project demonstrates LLM integration, prompt engineering, REST API development, database interaction, and query validation.

---

## 🚀 Overview

This application allows users to query a relational database using plain English instead of writing SQL manually.

### Example

**User Input:**

```
Show total expenses per category for last month
```

**System Flow:**

1. Convert natural language → SQL using LLM
2. Validate generated SQL query
3. Execute query on SQLite database
4. Return structured JSON response

---

## 🏗 System Architecture

```
User Input
    ↓
FastAPI Endpoint
    ↓
Prompt Engineering Layer
    ↓
LLM API (Text-to-SQL Generation)
    ↓
SQL Validation Layer
    ↓
SQLite Execution
    ↓
JSON Response
```

---

## 🛠 Tech Stack

* Python 3.10+
* FastAPI
* SQLite (Built-in Python database)
* LLM API (Google Gemini)
* Pydantic (Data validation)

---

## 📂 Project Structure

```
├── main.py              # FastAPI application
├── llm_service.py       # LLM integration & prompt construction
├── database.py          # SQLite connection & execution logic
├── validator.py         # SQL safety validation
├── expenses.db          # SQLite database file
├── requirements.txt
└── README.md
```

---

## 📊 Database Schema

### Table: `expenses`

| Column   | Type    |
| -------- | ------- |
| id       | INTEGER |
| category | TEXT    |
| amount   | FLOAT   |
| date     | DATE    |

---

## 🔍 API Endpoint

### POST `/query`

### Request Body

```json
{
  "query": "Show total expenses per category"
}
```

---

### Response

```json
{
  "generated_sql": "SELECT category, SUM(amount) AS total FROM expenses GROUP BY category;",
  "results": [
    {
      "category": "Food",
      "total": 500
    },
    {
      "category": "Transport",
      "total": 200
    }
  ]
}
```

---

## 🔐 SQL Safety Mechanism

To prevent unsafe or destructive queries:

* Only `SELECT` statements are allowed
* Queries containing `DROP`, `DELETE`, `UPDATE`, or `INSERT` are rejected
* Basic validation is applied before execution

This ensures database integrity and secure execution.

---

## 🧠 Prompt Engineering Strategy

The system uses schema-aware prompting:

* Database schema is included in the prompt
* Explicit instruction to generate only SELECT queries
* Structured output constraints to reduce hallucinations

This improves reliability and SQL generation accuracy.

---

## ⚙️ How It Works Internally

1. User sends natural language query via API.
2. Backend constructs a prompt including:

   * Database schema
   * Query constraints
3. LLM generates SQL query as text.
4. Query is validated for safety.
5. SQLite executes the query.
6. Results are formatted and returned as JSON.

---

## ⚠️ Limitations

* Accuracy depends on LLM capability
* Complex multi-table joins may require few-shot prompting
* No automatic query correction mechanism
* Single-table schema supported in current version

---

## 🔮 Future Improvements

* Add few-shot learning examples in prompt
* Support multi-table joins
* Implement retry mechanism for invalid SQL
* Add Docker support for containerization
* Add frontend UI (Streamlit/React)
* Deploy to cloud platform (AWS/GCP)

## 📌 Key Learning Outcomes

* LLM integration with backend systems
* Prompt engineering for structured output
* Secure SQL execution practices
* REST API development
* End-to-end AI system design

