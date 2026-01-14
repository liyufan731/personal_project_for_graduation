from database.dao.learning_dao import insert_learning_record
from service.mastery_service import update_mastery_after_learning
def record_learning(user_id, knowledge_id):
    """
    记录一次“完成学习”的行为
    """
    if not user_id or not knowledge_id:
        raise ValueError("学习行为参数不完整")

    insert_learning_record(
        user_id=user_id,
        knowledge_id=knowledge_id,
        action="finish"
    )

# ⭐ 新增：更新掌握度
    update_mastery_after_learning(user_id, knowledge_id)