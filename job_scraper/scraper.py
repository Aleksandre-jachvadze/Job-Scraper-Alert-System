import requests
from bs4 import BeautifulSoup

URL = "https://weworkremotely.com/categories/remote-programming-jobs"

def scrape_jobs():
    res = requests.get(URL, timeout=15)
    soup = BeautifulSoup(res.text, "html.parser")

    jobs = []
    for li in soup.select("section.jobs li"):
        title = li.find("span", class_="title")
        company = li.find("span", class_="company")
        link = li.find("a")

        if not title or not company:
            continue

        jobs.append({
            "title": title.text.strip(),
            "company": company.text.strip(),
            "link": "https://weworkremotely.com" + link["href"]
        })
    return jobs
