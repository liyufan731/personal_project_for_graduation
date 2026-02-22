from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "20030731")
)

def get_next_knowledge(knowledge_id):
    query = """
    MATCH (k:Knowledge {id: $kid})-[:NEXT]->(next)
    RETURN next.id AS id
    """
    with driver.session() as session:
        result = session.run(query, kid=knowledge_id)
        return [record["id"] for record in result]
