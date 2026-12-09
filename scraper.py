
import requests
import csv

from bs4 import BeautifulSoup
from urllib.parse import urljoin


# 1. URL sumber data
URL = "https://realpython.github.io/fake-jobs/"

# 2. Mengirim request ke website
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    URL,
    headers=headers,
    timeout=30
)

response.raise_for_status()

# 3. Membaca HTML
soup = BeautifulSoup(response.text, "html.parser")

# 4. Menemukan semua kartu pekerjaan
job_cards = soup.select("div.card")

jobs = []

# 5. Mengambil informasi setiap pekerjaan
for card in job_cards:

    title_element = card.select_one("h2.title")
    company_element = card.select_one("h3.company")
    location_element = card.select_one("p.location")

    # Mengambil link detail pekerjaan
    link_element = card.select_one(
        "a.card-footer-item"
    )

    # Menangani data yang mungkin kosong
    job_title = (
        title_element.get_text(strip=True)
        if title_element else ""
    )

    company_name = (
        company_element.get_text(strip=True)
        if company_element else ""
    )

    location = (
        location_element.get_text(strip=True)
        if location_element else ""
    )

    job_url = ""

    if link_element and link_element.get("href"):
        job_url = urljoin(
            URL,
            link_element["href"]
        )

    # Menyimpan hasil ekstraksi
    jobs.append({
        "job_title": job_title,
        "company_name": company_name,
        "location": location,
        "job_url": job_url
    })


# 6. Menyimpan data ke CSV
filename = "jobs.csv"

fieldnames = [
    "job_title",
    "company_name",
    "location",
    "job_url"
]

with open(
    filename,
    mode="w",
    newline="",
    encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(jobs)


# 7. Menampilkan hasil
print("Scraping berhasil!")
print(f"Total lowongan: {len(jobs)}")
print(f"File tersimpan: {filename}")
