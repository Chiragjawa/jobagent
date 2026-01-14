from roles import TECH_ROLES, NON_TECH_ROLES

def build_queries(category, employment, experience, location):
    roles = TECH_ROLES if category == "Tech" else NON_TECH_ROLES

    queries = []
    for role in roles:
        q = f"{role} {employment} {experience} {location}"
        queries.append(q.strip())

    return queries
