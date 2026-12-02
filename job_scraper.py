# BLUEPRINT | DONT EDIT

import requests
from bs4 import BeautifulSoup

response = requests.get(
    "https://berlinstartupjobs.com/engineering/",
    headers={
        "User-Agent":
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    })

skills = ["python", "typescript", "javascript", "rust"]

# /BLUEPRINT

# 👇🏻 YOUR CODE 👇🏻:
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}

all_jobs = []


def scrape_page(url):
    res = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")
    jobs = soup.find_all("li", class_="bjs-jlid")

    for job in jobs:
        title_tag = job.find("h4", class_="bjs-jlid__h")
        company_tag = job.find("a", class_="bjs-jlid__b")
        desc_tag = job.find("div", class_="bjs-jlid__description")
        link_tag = title_tag.find("a") if title_tag else None

        title = title_tag.get_text(strip=True) if title_tag else ""
        raw_link = link_tag["href"] if link_tag and link_tag.has_attr("href") else ""
        link = (
            f"https://berlinstartupjobs.com{raw_link}"
            if raw_link.startswith("/")
            else raw_link
        )
        company = company_tag.get_text(strip=True) if company_tag else ""
        description = desc_tag.get_text(strip=True) if desc_tag else ""

        all_jobs.append({
            "company": company,
            "title": title,
            "description": description,
            "link": link,
        })

    return soup


# 페이지네이션 처리
page = 1
while True:
    url = (
        "https://berlinstartupjobs.com/engineering/"
        if page == 1
        else f"https://berlinstartupjobs.com/engineering/page/{page}/"
    )
    soup = scrape_page(url)
    next_btn = soup.find("a", class_="next")
    if not next_btn:
        break
    page += 1

# 스킬별 페이지 스크래핑
for skill in skills:
    skill_url = f"https://berlinstartupjobs.com/skill-areas/{skill}/"
    scrape_page(skill_url)
# /YOUR CODE