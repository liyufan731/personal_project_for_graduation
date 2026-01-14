from database.dao.user_dao import (
    get_user_by_username,
    create_user
)

def login_or_register(username, age=None):
    """
    如果用户存在：登录
    如果用户不存在：注册
    """
    if not username:
        raise ValueError("用户名不能为空")

    user = get_user_by_username(username)

    # 1️⃣ 用户已存在 → 登录
    if user:
        user_id, username, user_age = user
        return {
            "user_id": user_id,
            "username": username,
            "age": user_age,
            "is_new": False
        }

    # 2️⃣ 用户不存在 → 注册
    if age is None:
        raise ValueError("新用户需要填写年龄")

    if age < 3 or age > 6:
        raise ValueError("年龄不合法")

    user_id = create_user(username, age)

    return {
        "user_id": user_id,
        "username": username,
        "age": age,
        "is_new": True
    }
