from .db import get_connection

# 1. 创建用户
def create_user(username, age):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO user (username, age)
        VALUES (?, ?)
    """, (username, age))

    user_id = cursor.lastrowid

    # 初始化用户画像
    cursor.execute("""
        INSERT INTO user_profile (
            user_id, cognitive_level, math_level, attention_span
        ) VALUES (?, ?, ?, ?)
    """, (user_id, 1, 1, 10))

    conn.commit()
    conn.close()
    return user_id


# 2. 获取用户基本信息
def get_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT user_id, username, age, register_time
        FROM user
        WHERE user_id = ?
    """, (user_id,))

    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None


# 3. 获取用户画像
def get_user_profile(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT cognitive_level, math_level, attention_span
        FROM user_profile
        WHERE user_id = ?
    """, (user_id,))

    profile = cursor.fetchone()
    conn.close()
    return dict(profile) if profile else None


# 4. 初始化兴趣模型（可选但推荐）
def init_interest_profile(user_id, categories):
    conn = get_connection()
    cursor = conn.cursor()

    for category in categories:
        cursor.execute("""
            INSERT OR IGNORE INTO interest_profile (
                user_id, knowledge_category, interest_score
            ) VALUES (?, ?, ?)
        """, (user_id, category, 0.5))

    conn.commit()
    conn.close()

def get_user_by_username(username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id, username, age FROM user WHERE username = ?",
        (username,)
    )
    row = cursor.fetchone()
    conn.close()

    return row  # None or (user_id, username, age)
