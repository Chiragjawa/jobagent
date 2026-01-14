def search(query, location):
    q = query.replace(" ", "%20")
    loc = location.replace(" ", "%20")

    return {
        "portal": "Wellfound",
        "apply_link": f"https://wellfound.com/jobs?search={q}&location={loc}"
    }
