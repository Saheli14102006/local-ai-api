from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
import requests

app = FastAPI(title="Local AI CRUD API")

# Database connection
def get_db():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create database table
def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS ai_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

create_table()


# Student data format
class Student(BaseModel):
    name: str
    age: int
    course: str


# CREATE - Add student
@app.post("/students")
def create_student(student: Student):

    conn = get_db()

    cursor = conn.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (student.name, student.age, student.course)
    )

    conn.commit()
    student_id = cursor.lastrowid
    conn.close()

    return {
        "message": "Student created successfully",
        "id": student_id
    }


# READ - Get all students
@app.get("/students")
def read_students():

    conn = get_db()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return [dict(student) for student in students]


# READ - Get one student
@app.get("/students/{student_id}")
def read_student(student_id: int):

    conn = get_db()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    conn.close()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return dict(student)


# UPDATE - Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    conn = get_db()

    cursor = conn.execute(
        """
        UPDATE students
        SET name = ?, age = ?, course = ?
        WHERE id = ?
        """,
        (student.name, student.age, student.course, student_id)
    )

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    if updated == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {"message": "Student updated successfully"}


# DELETE - Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    conn = get_db()

    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {"message": "Student deleted successfully"}


# AI Question format
class Question(BaseModel):
    question: str


# LOCAL AI ENDPOINT
@app.post("/ai/ask")
def ask_ai(data: Question):

    try:
        # Send question to Ollama
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": data.question,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()

        # Get AI answer
        answer = response.json()["response"]

        # Save question and answer in database
        conn = get_db()

        cursor = conn.execute(
            """
            INSERT INTO ai_history (question, answer)
            VALUES (?, ?)
            """,
            (data.question, answer)
        )

        conn.commit()
        history_id = cursor.lastrowid
        conn.close()

        return {
            "message": "AI answer generated successfully",
            "id": history_id,
            "question": data.question,
            "answer": answer
        }

    except requests.RequestException as error:
        raise HTTPException(
            status_code=503,
            detail=f"Could not connect to Ollama: {error}"
        )


# VIEW AI QUESTION HISTORY
@app.get("/ai/history")
def get_ai_history():
    conn = get_db()
    history = conn.execute(
        "SELECT * FROM ai_history ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in history]