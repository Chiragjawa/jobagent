def search(query, location):
    q = query.lower().replace(" ", "-")
    loc = location.lower()

    return {
        "portal": "Naukri",
        "apply_link": f"https://www.naukri.com/{q}-jobs-in-{loc}"
    }
