from database.dao.db import get_connection

def get_user_by_username(username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id, username, age FROM user WHERE username = ?",
        (username,)
    )
    row = cursor.fetchone()
    conn.close()

    return row #None or (user_id, username, age)


#创建用户
def create_user(username, age):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO user (username, age)
        VALUES (?, ?)                   
    """, (username, age))   #?是占位符,后面的元组用于替换占位符(注释不可在引号内)

    conn.commit()
    user_id = cursor.lastrowid #获取最后插入的id
    conn.close()

    return user_id