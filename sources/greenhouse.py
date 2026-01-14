import requests
from bs4 import BeautifulSoup

def get_company_jobs(company, url):
    jobs = []

    res = requests.get(url, timeout=10)
    soup = BeautifulSoup(res.text, "html.parser")

    for a in soup.select("a"):
        title = a.get_text(strip=True)
        link = a.get("href")

        if not title or not link:
            continue

        if "/jobs/" not in link:
            continue

        jobs.append({
            "company": company.title(),
            "role": title,
            "portal": "Company Careers (Greenhouse)",
            "apply_link": link if link.startswith("http") else url + link
        })

    return jobs
