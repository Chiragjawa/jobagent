def search(query, location):
    q = query.replace(" ", "%20")
    loc = location.replace(" ", "%20")

    return {
        "portal": "Foundit",
        "apply_link": f"https://www.foundit.in/srp/results?query={q}&locations={loc}"
    }
