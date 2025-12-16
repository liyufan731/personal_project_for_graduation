import json
from neo4j import GraphDatabase

driver = GraphDatabase.driver("neo4j://localhost:7687",
                               auth=("neo4j", "20030731"))

def import_graph(path):
    data = json.load(open(path, "r", encoding="utf8"))
    with driver.session() as s:
        for domain in data["domains"]:
            s.run("MERGE (:Domain {id:$id, name:$name})",
                  id=domain["id"], name=domain["name"])
            for concept in domain["concepts"]:
                s.run("""
                MERGE (c:Concept {id:$cid, name:$cname})
                MERGE (d:Domain {id:$did})-[:HAS_SUB]->(c)
                """, cid=concept["id"], cname=concept["name"], did=domain["id"])

                for node in concept["sub_concepts"]:
                    s.run("""
                    MERGE (k:Knowledge {
                        id:$id, name:$name, category:$category, sub_category:$sub_category,
                        level:$level, cognitive_stage:$cognitive_stage, description:$description,
                        importance:$importance, proficiency_threshold:$proficiency_threshold,
                        age_range:$age_range
                    })
                    MERGE (c:Concept {id:$cid})-[:HAS_SUB]->(k)
                    """, **node, cid=concept["id"])

                    for pre in node["prerequisites"]:
                        s.run("""
                        MATCH (a:Knowledge {id:$pre}), (b:Knowledge {id:$id})
                        MERGE (b)-[:PRECEDES]->(a)
                        """, pre=pre, id=node["id"])

import_graph("F:\\personal-code-repository\\math_Knowledge_graph.json")
