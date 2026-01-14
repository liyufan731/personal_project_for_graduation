from database.dao.mastery_dao import get_user_mastery
from graph.neo4j_dao import get_next_knowledge

def recommend_for_user(user_id, mastery_threshold=0.8, top_k=5):
    """
    基于规则的推荐算法
    """
    mastery_map = get_user_mastery(user_id)

    candidates = set()

    # 1. 找出未掌握的知识点
    for kid, mastery in mastery_map.items():
        if mastery < mastery_threshold:
            next_nodes = get_next_knowledge(kid)
            candidates.update(next_nodes)

    # 2. 去重 & 排序（简单规则）
    recommended = list(candidates)[:top_k]

    return recommended
