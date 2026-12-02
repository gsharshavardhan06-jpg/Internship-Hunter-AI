import re
from services.internship_api import fetch_jobs, clean_description


def find_internships(company):

    jobs = fetch_jobs(company)

    internships = []

    for job in jobs:

        title = job.get("title", "").lower()

        if re.search(r"\b(intern|interns|internship|internships)\b", title):

            internships.append({
                "id": job.get("id"),
                "company": company,
                "title": job.get("title"),
                "location": job.get("location", {}).get("name"),
                "apply_url": job.get("absolute_url"),
                "description": clean_description(
                    job.get("content", "")
                )
            })

    return internships


def search_multiple_companies(companies):

    all_internships = []

    for company in companies:

        try:
            internships = find_internships(company)

            all_internships.extend(internships)

            print(f"{company}: {len(internships)} internships found")

        except Exception as e:

            print(f"Error fetching {company}: {e}")

    return all_internships