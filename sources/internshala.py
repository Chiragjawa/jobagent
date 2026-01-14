def search(query, location):
    q = query.lower().replace(" ", "-")
    loc = location.lower()

    return {
        "portal": "Internshala",
        "apply_link": f"https://internshala.com/internships/{q}-internship-in-{loc}"
    }
