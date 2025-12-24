import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "learning.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def init_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        sql_script = f.read()

    cursor.executescript(sql_script)
    conn.commit()
    conn.close()

    print("数据库初始化完成，所有表已创建。")


if __name__ == "__main__":
    init_database()
