def get_all_knowledge_points():
    """
    系统内置知识点（后续可替换为数据库 / Neo4j）
    """
    return [
        {
            "knowledge_id": "number_1_10",
            "title": "1-10 数的认识",
            "difficulty": 1
        },
        {
            "knowledge_id": "number_add_10",
            "title": "10以内加法",
            "difficulty": 2
        },
        {
            "knowledge_id": "number_sub_10",
            "title": "10以内减法",
            "difficulty": 2
        }
    ]
