from database.dao.db import get_connection

def get_mastery(user_id, knowledge_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT mastery_level
        FROM knowledge_mastery
        WHERE user_id = ? AND knowledge_id = ?
    """, (user_id, knowledge_id))

    row = cursor.fetchone()
    conn.close()

    return row[0] if row else None


def insert_mastery(user_id, knowledge_id, mastery_level):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO knowledge_mastery (user_id, knowledge_id, mastery_level)
        VALUES (?, ?, ?)
    """, (user_id, knowledge_id, mastery_level))

    conn.commit()
    conn.close()


def update_mastery(user_id, knowledge_id, mastery_level):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE knowledge_mastery
        SET mastery_level = ?
        WHERE user_id = ? AND knowledge_id = ?
    """, (mastery_level, user_id, knowledge_id))

    conn.commit()
    conn.close()
