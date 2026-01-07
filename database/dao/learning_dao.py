import os
import sqlite3

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "learning.db"
)

def get_connection():
    return sqlite3.connect(DB_PATH)

def add_learning_record(user_id, knowledge_id, score, duration, is_correct):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO learning_record (
            user_id, knowledge_id, action_type, score, duration, is_correct
        ) VALUES (?, ?, 'practice', ?, ?, ?)
    """, (user_id, knowledge_id, score, duration, is_correct))

    conn.commit()
    conn.close()
