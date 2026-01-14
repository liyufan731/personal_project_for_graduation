from database.dao.learning_dao import get_learned_knowledge_ids
from service.knowledge_service import get_all_knowledge_points

def get_today_recommendation(user_id, limit=1):
    """
    推荐用户“还没学过的知识点”
    """
    learned_ids = get_learned_knowledge_ids(user_id)
    all_knowledge = get_all_knowledge_points()

    # 过滤已学过的
    unlearned = [
        k for k in all_knowledge
        if k["knowledge_id"] not in learned_ids
    ]

    # 简单策略：按难度升序
    unlearned.sort(key=lambda x: x["difficulty"])

    return unlearned[:limit]
