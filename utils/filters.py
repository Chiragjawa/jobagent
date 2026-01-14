def is_matching(title, keywords, employment, location):
    t = title.lower()

    # keyword match (soft)
    if not any(k in t for k in keywords):
        return False

    # internship check (soft)
    if employment.lower() == "internship":
        if not any(x in t for x in ["intern", "internship", "graduate", "trainee"]):
            return False

    # location is OPTIONAL (most portals don't show it)
    return True
