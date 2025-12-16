import json
from neo4j import GraphDatabase

# ===============================
# 1. Neo4j 连接配置
# ===============================
driver = GraphDatabase.driver(
    "neo4j://localhost:7687",
    auth=("neo4j", "20030731")
)

# ===============================
# 2. 主导入函数
# ===============================
def import_knowledge_graph(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    with driver.session() as session:
        # ---------- Domain ----------
        for domain in data["domains"]:
            session.run(
                """
                MERGE (d:Domain {id: $id})
                SET d.name = $name
                """,
                id=domain["id"],
                name=domain["name"]
            )

            for concept in domain["concepts"]:
                session.run(
                    """
                    MERGE (c:Concept {id: $cid})
                    SET c.name = $cname
                    WITH c
                    MATCH (d:Domain {id: $did})
                    MERGE (d)-[:HAS_CONCEPT]->(c)
                    """,
                    cid=concept["id"],
                    cname=concept["name"],
                    did=domain["id"]
                )

        # ---------- Cognitive Stage ----------
        for stage in data["cognitive_stages"]:
            session.run(
                """
                MERGE (cs:CognitiveStage {id: $id})
                SET cs.name = $name
                """,
                id=stage["id"],
                name=stage["name"]
            )

        # ---------- Knowledge Nodes ----------
        for k in data["knowledge_nodes"]:
            session.run(
                """
                MERGE (k:Knowledge {id: $id})
                SET k.name = $name,
                    k.age_range = $age_range,
                    k.difficulty = $difficulty,
                    k.importance = $importance
                WITH k
                MATCH (d:Domain {id: $did})
                MATCH (c:Concept {id: $cid})
                MATCH (cs:CognitiveStage {id: $csid})
                MERGE (d)-[:HAS_KNOWLEDGE]->(k)
                MERGE (c)-[:HAS_KNOWLEDGE]->(k)
                MERGE (k)-[:BELONGS_TO_STAGE]->(cs)
                """,
                id=k["id"],
                name=k["name"],
                age_range=k["age_range"],
                difficulty=k["difficulty"],
                importance=k["importance"],
                did=k["domain_id"],
                cid=k["concept_id"],
                csid=k["cognitive_stage"]
            )

        # ---------- Relations (PREREQUISITE) ----------
        for rel in data["relations"]:
            if rel["type"] == "PREREQUISITE":
                session.run(
                    """
                    MATCH (a:Knowledge {id: $from_id})
                    MATCH (b:Knowledge {id: $to_id})
                    MERGE (a)-[:PREREQUISITE]->(b)
                    """,
                    from_id=rel["from"],
                    to_id=rel["to"]
                )

    print("✅ 知识图谱已成功导入 Neo4j")


# ===============================
# 3. 程序入口
# ===============================
if __name__ == "__main__":
    import_knowledge_graph("F:\\personal-code-repository\\math_Knowledge_graph.json")
