def search(query, location):
    q = query.replace(" ", "+")
    loc = location.replace(" ", "+")

    return {
        "portal": "Indeed",
        "apply_link": f"https://in.indeed.com/jobs?q={q}&l={loc}"
    }
