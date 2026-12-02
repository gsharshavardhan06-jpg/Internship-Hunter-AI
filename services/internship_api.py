import requests
from bs4 import BeautifulSoup
from html import unescape


def fetch_jobs(company):

    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"

    response = requests.get(
        url,
        params={"content": "true"},
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    return data.get("jobs", [])


def clean_description(description):

    description = unescape(description or "")

    soup = BeautifulSoup(description, "html.parser")

    return soup.get_text(separator=" ", strip=True)