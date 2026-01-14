def search(query, location):
    q = query.replace(" ", "+")
    return {
        "portal": "Workday",
        "link": f"https://www.google.com/search?q=site:myworkdayjobs.com+{q}+{location}"
    }
