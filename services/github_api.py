
import requests
import re


def fetch_repositories(username):

    username = username.strip()

    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", username):
        raise ValueError("Invalid GitHub username")

    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(
        url,
        params={
            "per_page": 100,
            "sort": "updated"
        },
        headers={
            "Accept": "application/vnd.github+json"
        },
        timeout=20
    )

    response.raise_for_status()

    repositories = response.json()

    projects = []

    for repo in repositories:

        projects.append({
            "name": repo["name"],
            "description": repo.get("description"),
            "language": repo.get("language"),
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "is_fork": repo["fork"],
            "url": repo["html_url"],
            "updated_at": repo["updated_at"]
        })

    return projects
