import os
import sqlite3

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "learning.db"
)

def get_connection():
    return sqlite3.connect(DB_PATH)

def insert_learning_record(user_id, knowledge_id, action):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO learning_record (user_id, knowledge_id, action)
        VALUES (?, ?, ?)
    """, (user_id, knowledge_id, action))

    conn.commit()
    conn.close()

def get_learned_knowledge_ids(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT knowledge_id
        FROM learning_record
        WHERE user_id = ?
          AND action = 'finish'
    """, (user_id,))

    rows = cursor.fetchall()
    conn.close()

    return {row[0] for row in rows}

