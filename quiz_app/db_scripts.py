import sqlite3

DB_NAME = "quiz.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS quizzes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quiz_id INTEGER,
        question TEXT,
        right_answer TEXT,
        wrong1 TEXT,
        wrong2 TEXT,
        wrong3 TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_sample_data():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM quizzes")
    if cur.fetchone()[0] == 0:
        # Add a quiz
        cur.execute("INSERT INTO quizzes (name) VALUES (?)", ("General Knowledge",))
        quiz_id = cur.lastrowid

        # 10 questions total
        questions = [
            (quiz_id, "Capital of France?", "Paris", "London", "Berlin", "Madrid"),
            (quiz_id, "2 + 2 = ?", "4", "3", "5", "6"),
            (quiz_id, "Largest planet?", "Jupiter", "Earth", "Mars", "Venus"),
            (quiz_id, "H2O is?", "Water", "Oxygen", "Hydrogen", "Carbon Dioxide"),
            (quiz_id, "What name is spelled forwards and backwards?", "Hannah", "Josh", "Noah", "Celeste"),
        ]

        cur.executemany("""
        INSERT INTO questions
        (quiz_id, question, right_answer, wrong1, wrong2, wrong3)
        VALUES (?, ?, ?, ?, ?, ?)
        """, questions)

    conn.commit()
    conn.close()



def get_quises():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM quizzes")
    data = cur.fetchall()
    conn.close()
    return data


def get_question_after(last_question_id, quiz_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT id, question, right_answer, wrong1, wrong2, wrong3
    FROM questions
    WHERE quiz_id = ? AND id > ?
    ORDER BY id
    LIMIT 1
    """, (quiz_id, last_question_id))

    question = cur.fetchone()
    conn.close()
    return question


def check_answer(question_id, answer):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT right_answer FROM questions WHERE id = ?", (question_id,))
    correct = cur.fetchone()

    conn.close()

    return correct and correct[0] == answer
