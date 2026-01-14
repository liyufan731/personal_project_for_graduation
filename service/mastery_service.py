from database.dao.mastery_dao import (
    get_mastery,
    insert_mastery,
    update_mastery
)

INCREMENT = 0.2
MAX_MASTERY = 1.0

def update_mastery_after_learning(user_id, knowledge_id):
    """
    学习完成后更新掌握度
    """
    current = get_mastery(user_id, knowledge_id)

    if current is None:
        # 第一次学这个知识点
        insert_mastery(
            user_id=user_id,
            knowledge_id=knowledge_id,
            mastery_level=INCREMENT
        )
    else:
        new_value = min(current + INCREMENT, MAX_MASTERY)
        update_mastery(
            user_id=user_id,
            knowledge_id=knowledge_id,
            mastery_level=new_value
        )
