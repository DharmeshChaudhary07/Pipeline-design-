
# --------------------------------------------------------------
# Project 3: GitHub repo analytics (Bearer token, Link header, rate limits)
# --------------------------------------------------------------

# API:  GitHub REST API. Docs: https://docs.github.com/en/rest
# Pagination guide: https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api
# Create a token: https://github.com/settings/tokens (a fine-grained token with read-only public access is enough)
# New skills: `Authorization: Bearer <token>`, `Link` header pagination via `response.links`, rate-limit headers, secrets in `.env`.

# What to build
# 1. Pick a repo with plenty of history (for example `pandas-dev/pandas` or `apache/airflow`).
# 2. Pull `GET /repos/{owner}/{repo}/issues?state=all&per_page=100` and page through it by following `response.links["next"]`. Try 10 or 20 pages first, because the full history is huge.
# 3. Also pull commits and contributors for the same repo.
# 4. Load `issues`, `commits` and `contributors` tables, then write 3 to 5 SQL queries: issues opened per month, top contributors, average time to close.

# Checklist
# - Run once without a token and once with it, and compare the `x-ratelimit-limit` and `x-ratelimit-remaining`response headers. This is the clearest way to see why authentication matters.
# - Read and log the rate-limit headers on every response. Sleep until reset when `remaining` reaches 0.
# - Break it on purpose: use a wrong token and note the `401`, then a token without enough permissions and note the `403`.
# - The token goes in `.env` and never in code. Don't print the `Authorization` header.

import os
import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.environ["GITHUB_TOKEN"]
url = 'https://api.github.com/repos/apache/airflow/issues'
params = {"state": "all", "per_page": 100}
header = {'authorization': f'bearer {token}'}

row = []
for page in range(10):
    response = requests.get(url, params=params, headers=header, timeout=10)
    response.raise_for_status()
    data = response.json()

    for item in data:
        record = {
            "id": item["id"],
            "number": item["number"],
            "title": item["title"],
            "state": item["state"],
            "created_at": item["created_at"],
            "closed_at": item["closed_at"],
            "is_pr": "pull_request" in item,
            "user.login": item["user"]["login"],
            "comment": item["comments"]
        }
        row.append(record)

    next_link = response.links.get('next')
    if not next_link:
        break
    url = next_link['url']

print(len(row))