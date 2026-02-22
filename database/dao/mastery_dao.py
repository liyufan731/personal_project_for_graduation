from .db import get_connection
def update_mastery(user_id, knowledge_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*), SUM(is_correct)
        FROM learning_record
        WHERE user_id = ? AND knowledge_id = ?
    """, (user_id, knowledge_id))

    total, correct = cursor.fetchone()
    mastery = (correct / total) if total else 0

    cursor.execute("""
        INSERT INTO knowledge_progress (
            user_id, knowledge_id, learn_count, correct_rate, mastery_level
        ) VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(user_id, knowledge_id)
        DO UPDATE SET
            learn_count = excluded.learn_count,
            correct_rate = excluded.correct_rate,
            mastery_level = excluded.mastery_level,
            last_learn_time = CURRENT_TIMESTAMP
    """, (user_id, knowledge_id, total, mastery, mastery))

    conn.commit()
    conn.close()
