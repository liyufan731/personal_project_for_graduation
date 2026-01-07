from database.dao.user_dao import create_user, get_user, get_user_profile
from database.dao.learning_dao import add_learning_record
from database.dao.mastery_dao import update_mastery

def main():
    print("=== 幼儿数学个性化学习平台：流程测试 ===")

    user_id = create_user("demo_child", 5)
    print(f"[1] 用户创建完成，user_id = {user_id}")

    knowledge_id = "number_add_10"
    add_learning_record(
        user_id=user_id,
        knowledge_id=knowledge_id,
        score=85,
        duration=300,
        is_correct=1
    )
    print(f"[2] 学习行为已记录：{knowledge_id}")

    update_mastery(user_id, knowledge_id)
    print(f"[3] 知识点掌握度已更新：{knowledge_id}")

    user_info = get_user(user_id)
    profile = get_user_profile(user_id)

    print("[4] 当前用户信息：", user_info)
    print("[4] 当前用户画像：", profile)
    print("=== 流程测试结束 ===")

if __name__ == "__main__":
    main()

