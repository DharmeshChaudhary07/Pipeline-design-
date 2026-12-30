
import json
import glob
from datetime import date
import os 
import pandas as pd

def read_bronze(name):
        records = []
        pattern = f'bronze/{name}_{date.today()}_page_*.json'

        for path in glob.glob(pattern):
            with open(path, 'r') as f:
                records.extend(json.load(f))
        return records

issues = read_bronze("issues")
commits = read_bronze("commits")
contributors = read_bronze("contributors")

issue_rows = []
for item in issues:
    issue_rows.append({
        "id": item["id"],
        "number": item["number"],
        "title": item["title"],
        "state": item["state"],
        "created_at": item["created_at"],
        "closed_at": item["closed_at"],
        "is_pr": "pull_request" in item,
        "user_login": item["user"]["login"] if item["user"] else None,
        "comments": item["comments"]
    })

commit_rows = []
for item in commits:
    commit_rows.append({
        "sha": item["sha"],
        "author_login": item["author"]["login"] if item["author"] else None,
        "commit_date": item["commit"]["author"]["date"]
    })

contributor_rows = []
for item in contributors:
    contributor_rows.append({
        "id": item["id"],
        "login": item["login"],
        "contributions": item["contributions"]
    })

issues_df = pd.DataFrame(issue_rows).drop_duplicates(subset="id")
commits_df = pd.DataFrame(commit_rows).drop_duplicates(subset="sha")
contributors_df = pd.DataFrame(contributor_rows).drop_duplicates(subset="id")

issues_df["created_at"] = pd.to_datetime(issues_df["created_at"])
issues_df["closed_at"] = pd.to_datetime(issues_df["closed_at"])
commits_df["commit_date"] = pd.to_datetime(commits_df["commit_date"])

os.makedirs("silver", exist_ok=True)

for name, df in [("issues", issues_df), ("commits", commits_df), ("contributors", contributors_df)]:
    df.to_parquet(f"silver/{name}.parquet", index=False)
    print(name, df.shape)
    print(df.isnull().sum())
