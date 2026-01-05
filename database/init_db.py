import sqlite3

def init_db():
    conn = sqlite3.connect("learning.db")
    cursor = conn.cursor()

    with open("schema.sql", "r", encoding = "utf-8") as f:
        cursor.executescript(f.read())
        #插入测试用户
        cursor.execute("""
            INSERT OR IGNORE INTO user (user_id, username, age)
            VALUES (1, 'test_user', 5)
        """)

        conn.commit()
        conn.close()

if __name__ == "__main__":
    init_db()