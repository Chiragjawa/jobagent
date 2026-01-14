from utils.query_builder import build_queries

from sources import (
    linkedin,
    indeed,
    naukri,
    internshala,
    wellfound,
    foundit
)

SOURCES = [
    linkedin,
    indeed,
    naukri,
    internshala,
    wellfound,
    foundit
]

def run_agent(category, employment, experience, location, company=None):
    results = []

    queries = build_queries(category, employment, experience, location)

    for q in queries:
        if company:
            q = f"{company} {q}"

        for source in SOURCES:
            res = source.search(q, location)
            results.append({
                "company": res["portal"],     # 🔥 FIX HERE
                "role": q,
                "portal": res["portal"],
                "apply_link": res["apply_link"]
            })

    return results
