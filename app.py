from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
from google import genai


# ---------------- GEMINI FUNCTION ---------------- #

def get_gemini_response(question, prompt):

    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=f"{prompt}\n\nQuestion: {question}"
    )

    return response.text.strip()


# ---------------- DATABASE FUNCTION ---------------- #

def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows


# ---------------- PROMPT ---------------- #

prompt = """
You are an expert in converting English questions to SQL query.
The SQL database has the name STUDENT and has the following columns:
NAME, CLASS, SECTION, MARKS.

Example 1:
How many entries of records are present?
SQL: SELECT COUNT(*) FROM STUDENT;

Example 2:
Tell me all students studying in Data Science class?
SQL: SELECT * FROM STUDENT WHERE CLASS = 'Data Science';

Do not include ``` or any explanation.
Only return pure SQL query.
"""


# ---------------- STREAMLIT UI ---------------- #

st.set_page_config(page_title="NL2SQL App")
st.header("Gemini NL2SQL App")

question = st.text_input("Ask a question about student database:")
submit = st.button("Submit")


if submit and question:

    # Get SQL from Gemini
    sql_query = get_gemini_response(question, prompt)

    st.subheader("Generated SQL Query:")
    st.code(sql_query)

    try:
        # Execute SQL
        data = read_sql_query(sql_query, "student.db")

        st.subheader("Query Result:")

        if len(data) == 0:
            st.write("No data found.")
        else:
            for row in data:
                st.write(row)

    except Exception as e:
        st.error(f"Error executing SQL: {e}")