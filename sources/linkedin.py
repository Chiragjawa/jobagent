def search(query, location):
    q = query.replace(" ", "%20")
    loc = location.replace(" ", "%20")

    return {
        "portal": "LinkedIn",
        "apply_link": f"https://www.linkedin.com/jobs/search/?keywords={q}&location={loc}"
    }
